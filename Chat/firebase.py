"""Server-side Firebase helpers: sign-in tokens and conversation records."""
import firebase_admin
from firebase_admin import auth, firestore
import os

PREFIX = os.environ.get("CHAT_ID_PREFIX", "")


def chat_id(user):
    return f"{PREFIX}{user.pk}"

def _init():
    try:
        firebase_admin.get_app()
    except ValueError:
        firebase_admin.initialize_app()


def create_token(user):
    _init()
    token = auth.create_custom_token(chat_id(user))
    return token.decode("utf-8") if isinstance(token, bytes) else token


def get_conversation(conv_id):
    _init()
    snap = firestore.client().collection("conversations").document(conv_id).get()
    return snap.to_dict() if snap.exists else None


def get_or_create_conversation(post, buyer):
    """One conversation per buyer per post. Returns its id."""
    _init()
    conv_id = f"{PREFIX}{post.pk}_{buyer.pk}"
    ref = firestore.client().collection("conversations").document(conv_id)
    if not ref.get().exists:
        ref.set({
            "postId": post.pk,
            "postTitle": post.title,
            "sellerId": chat_id(post.author),
            "sellerName": post.author.username,
            "buyerId": chat_id(buyer),
            "buyerName": buyer.username,
            "participants": [chat_id(buyer), chat_id(post.author)],
            "lastMessage": "",
            "updatedAt": firestore.SERVER_TIMESTAMP,
        })
    return conv_id

def delete_conversations_for_post(post):
    db = firestore.client()
    convs = (
        db.collection("conversations")
        .where(filter=firestore.FieldFilter("postId", "==", post.pk))
        .where(filter=firestore.FieldFilter("sellerId", "==", chat_id(post.author)))
        .stream()
    )
    for conv in convs:
        db.recursive_delete(conv.reference)