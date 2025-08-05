from django.urls import path
from forms import views
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import TemplateView

urlpatterns = [
    path("", views.home, name="home"),
# accounts/urls.py
    path('register/', views.create_user, name='register'),
    path("index.html", TemplateView.as_view(template_name="index.html"), name="index"),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('filter/', views.searchfiltering, name='filter'),
    path('submission/', views.submission, name='submission'),
    path('review/', views.review, name='review'),
    path('trail-approval/', views.trail_approval, name='trail-approval'),
    path('user-management/', views.user_management, name='user-management'),
    path('reported-review/', views.reported_review, name='reported-review'),
    path('comment/', views.comment, name='comments'),
]
