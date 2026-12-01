from django.urls import path
from . import views

urlpatterns = [
    path("", views.inbox, name="chat_inbox"), # /chat/
    path("start/<int:post_id>/", views.start_chat, name="chat_start"), # /chat/start/5/
    path("<str:conv_id>/", views.chat_room, name="chat_room"), # /chat/5_7/
]