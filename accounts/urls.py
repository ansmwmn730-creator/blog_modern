from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    
    path('register/', views.register, name='register'),
    
    path('login/', views.user_login, name='login'),
    
    path('demo-login/', views.demo_login, name='demo_login'),
    
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    
    path('change-password/', views.change_password, name='change_password'),
    
    path('password-reset/', auth_views.PasswordResetView.as_view(
    template_name='accounts/password_reset.html'
), name='password_reset'),

	path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
    template_name='accounts/password_reset_done.html'
), name='password_reset_done'),

	path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
    template_name='accounts/password_reset_confirm.html'
), name='password_reset_confirm'),

	path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
    template_name='accounts/password_reset_complete.html'
), name='password_reset_complete'),
    
]