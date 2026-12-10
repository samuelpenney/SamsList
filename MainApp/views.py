from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.db.models import Q, F
from django.urls import reverse_lazy
from .models import Post, find_location
import logging
from Chat.firebase import delete_conversations_for_post

class BlogListView(ListView):
    model = Post
    template_name = "home.html"
    context_object_name = 'posts'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get("q", "").strip()
        posts = Post.objects.all()
        zipcode = self.request.GET.get("z", "").strip()

        if query:
            posts = posts.filter(
                Q(title__icontains=query) | Q(body__icontains=query)
            )

        if zipcode:
            fips = find_location(zipcode)
            posts = posts.filter(
                county_fips=fips
            )
            print(fips)

        context["posts"] = posts
        context["query"] = query

        return context
    
class BlogDetailView(DetailView):
    model = Post
    template_name = "post_detail.html"

class BlogCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "post_new.html"
    fields = ["title", "zip_code", "price", "category", "body", "image"]
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class BlogUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    template_name = "post_edit.html"
    fields = ["title", "body", "price", "category", "zip_code", "image"]
    def test_func(self):
        return self.get_object().author == self.request.user

class BlogDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = "post_delete.html"
    success_url = reverse_lazy("home")

    def test_func(self):
        return self.get_object().author == self.request.user

    def form_valid(self, form):
        try:
            delete_conversations_for_post(self.object)
        except Exception:
            logging.exception("Could not delete chats for post %s", self.object.pk)
        return super().form_valid(form)


from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"

class PrivacyView(TemplateView):
    template_name = "privacy.html"