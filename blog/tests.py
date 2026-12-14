from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Comment, Post


class Module9Tests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='penulis', password='Sandi-kuat-123!')
        self.post = Post.objects.create(
            author=self.user,
            title='Tulisan uji',
            text='Isi tulisan uji',
            published_date=timezone.now(),
        )

    def test_login_page_and_login_redirect(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        response = self.client.post(reverse('login'), {'username': 'penulis', 'password': 'Sandi-kuat-123!'})
        self.assertRedirects(response, '/')

    def test_post_creation_requires_login_and_assigns_author(self):
        url = reverse('post_new')
        self.assertRedirects(self.client.get(url), f'{reverse("login")}?next={url}')
        self.client.login(username='penulis', password='Sandi-kuat-123!')
        response = self.client.post(url, {'title': 'Baru', 'text': 'Isi baru'})
        self.assertRedirects(response, reverse('post_detail', args=[2]))
        self.assertEqual(Post.objects.get(pk=2).author, self.user)

    def test_only_author_or_staff_can_edit(self):
        other = get_user_model().objects.create_user(username='lain', password='Sandi-lain-123!')
        self.client.login(username='lain', password='Sandi-lain-123!')
        self.assertEqual(self.client.get(reverse('post_edit', args=[self.post.pk])).status_code, 403)
        self.client.login(username='penulis', password='Sandi-kuat-123!')
        self.assertEqual(self.client.get(reverse('post_edit', args=[self.post.pk])).status_code, 200)
        self.assertNotEqual(other, self.user)

    def test_comment_is_saved_but_hidden_until_approved(self):
        url = reverse('add_comment_to_post', args=[self.post.pk])
        response = self.client.post(url, {'author': 'Pembaca', 'text': 'Komentar uji'})
        self.assertRedirects(response, reverse('post_detail', args=[self.post.pk]))
        comment = Comment.objects.get()
        self.assertEqual(comment.post, self.post)
        self.assertNotContains(self.client.get(reverse('post_detail', args=[self.post.pk])), 'Komentar uji')
        comment.approve()
        self.assertContains(self.client.get(reverse('post_detail', args=[self.post.pk])), 'Komentar uji')

    def test_signup_valid_and_invalid(self):
        url = reverse('signup')
        self.assertEqual(self.client.get(url).status_code, 200)
        response = self.client.post(url, {
            'username': 'anggota', 'password1': 'Sandi-Unik-571!', 'password2': 'Sandi-Unik-571!',
        })
        self.assertRedirects(response, reverse('login'))
        self.assertTrue(get_user_model().objects.get(username='anggota').check_password('Sandi-Unik-571!'))
        count = get_user_model().objects.count()
        self.assertEqual(self.client.post(url, {'username': 'anggota'}).status_code, 200)
        self.assertEqual(get_user_model().objects.count(), count)

    def test_invalid_comment_and_missing_post(self):
        self.assertEqual(self.client.post(reverse('add_comment_to_post', args=[self.post.pk]), {}).status_code, 200)
        self.assertEqual(Comment.objects.count(), 0)
        self.assertEqual(self.client.get(reverse('post_detail', args=[999])).status_code, 404)

    def test_cascade_and_approved_count(self):
        Comment.objects.create(post=self.post, author='A', text='Tertunda')
        Comment.objects.create(post=self.post, author='B', text='Disetujui', approved_comment=True)
        self.assertContains(self.client.get('/'), 'Komentar: 1')
        self.post.delete()
        self.assertEqual(Comment.objects.count(), 0)

    def test_csrf_and_logout_get_keeps_session(self):
        from django.test import Client
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)
        self.assertEqual(client.post(reverse('logout')).status_code, 403)
        client.get(reverse('logout'))
        self.assertIn('_auth_user_id', client.session)

    def test_logout_requires_post(self):
        self.client.login(username='penulis', password='Sandi-kuat-123!')
        self.assertEqual(self.client.get(reverse('logout')).status_code, 302)
        self.assertRedirects(self.client.post(reverse('logout')), '/')
        self.assertNotIn('_auth_user_id', self.client.session)
