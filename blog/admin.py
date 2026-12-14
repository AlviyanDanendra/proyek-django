from django.contrib import admin

from .models import Comment, Post


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date', 'published_date')
    list_filter = ('published_date', 'created_date')
    search_fields = ('title', 'text', 'author__username')
    inlines = (CommentInline,)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'created_date', 'approved_comment')
    list_filter = ('approved_comment', 'created_date')
    search_fields = ('author', 'text', 'post__title')
    actions = ('approve_comments',)

    @admin.action(description='Setujui komentar terpilih')
    def approve_comments(self, request, queryset):
        queryset.update(approved_comment=True)
