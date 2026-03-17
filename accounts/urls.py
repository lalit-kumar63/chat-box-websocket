from django.urls import path
from .views import home, user_login, register, user_logout, searched

urlpatterns = [
    path('', home, name='home'),
    path('accounts/login/', user_login, name='login'),
    path('accounts/register/', register, name='register'),
    path('accounts/logout/', user_logout, name='logout'),
    path('searched/', searched, name='searched'),
]
