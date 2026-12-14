"""URL configuration for mysite project."""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from blog import views as blog_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/signup/', blog_views.signup, name='signup'),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', blog_views.custom_logout, name='logout'),
    path('', include('blog.urls')),
]
