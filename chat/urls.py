
from django.urls import path
from .views import ChatRoom, get_messages
urlpatterns = [
    path('<str:username>/', ChatRoom, name='chat'),
    path('<str:username>/get_messages/', get_messages, name='get_messages')
]