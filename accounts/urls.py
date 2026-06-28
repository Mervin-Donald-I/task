from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile_page, name='profile'),
    path('api/profile/', views.profile_api, name='profile_api'),
    path('check-session/', views.check_session, name='check_session'),
    path('logout/', views.logout_view, name='logout'),
]