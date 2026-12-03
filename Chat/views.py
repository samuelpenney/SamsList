from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from MainApp.models import Post
from .firebase import chat_id, create_token, get_conversation, get_or_create_conversation


@login_required
def inbox(request):
    return render(request, "Chat/inbox.html", {
        "firebase_token": create_token(request.user),
    })


@login_required
@require_POST
def start_chat(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if post.author == request.user:
        return redirect(post)  # can't message yourself
    conv_id = get_or_create_conversation(post, request.user)
    return redirect("chat_room", conv_id=conv_id)


@login_required
def chat_room(request, conv_id):
    conv = get_conversation(conv_id)
    my_id = chat_id(request.user)
    if conv is None or my_id not in conv["participants"]:
        raise Http404  # not your conversation
    i_am_buyer = conv["buyerId"] == my_id
    return render(request, "Chat/room.html", {
        "conv_id": conv_id,
        "my_id": my_id,
        "post_id": conv["postId"],
        "post_title": conv["postTitle"],
        "other_name": conv["sellerName"] if i_am_buyer else conv["buyerName"],
        "firebase_token": create_token(request.user),
    })