from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.db.models import Q, Max
from django.urls import reverse_lazy
from .models import Post, CATEGORY_CHOICES, find_location
import logging
from Chat.firebase import delete_conversations_for_post

class BlogListView(ListView):
    model = Post
    template_name = "home.html"
    context_object_name = 'posts'

    def filters(self):
        return {key: value.strip() for key, value in self.request.GET.items()}

    def get_queryset(self):
        f = self.filters()
        posts = Post.objects.all()
        zipcode = self.request.GET.get("z", "").strip()

        if f.get("q"):
            posts = posts.filter(Q(title__icontains=f["q"]) | Q(body__icontains=f["q"]))
        if f.get("category"):
            posts = posts.filter(category=f["category"])
        # isdecimal() rejects junk like "abc" or "-5", so a bad URL just ignores that filter
        if f.get("min_price", "").isdecimal():
            posts = posts.filter(price__gte=int(f["min_price"]))
        if f.get("max_price", "").isdecimal():
            posts = posts.filter(price__lte=int(f["max_price"]))
        # matches every post in the same county; junk like "abc" is ignored, an unknown zip matches nothing
        if f.get("zip", "").isdecimal():
            fips = find_location(f["zip"])
            posts = posts.filter(county_fips=fips) if fips else posts.none()
        """
        if zipcode:
            fips = find_location(zipcode)
            posts = posts.filter(
                county_fips=fips
            )
            print(fips)
        """
        return posts

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        f = self.filters()
        has_min = f.get("min_price", "").isdecimal()
        has_max = f.get("max_price", "").isdecimal()
        ceiling = Post.objects.aggregate(Max("price"))["price__max"] or 0

        context["categories"] = CATEGORY_CHOICES
        context["filtering"] = any(f.values())
        context["filter_count"] = sum(map(bool, [f.get("category"), has_min or has_max, f.get("zip")]))
        context["price_ceiling"] = ceiling
        context["price_min"] = int(f["min_price"]) if has_min else 0
        context["price_max"] = int(f["max_price"]) if has_max else ceiling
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