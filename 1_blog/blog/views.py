from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from .models import Post

class SignUp(CreateView):
    form_class = UserCreationForm
    template_name = "registration/signup.html"
    success_url = "/accounts/login/"

class PostList(ListView):
    model = Post
    ordering = "-created_at"
    paginate_by = 5

    def get_queryset(self):
        posts = super().get_queryset()
        q = self.request.GET.get("q", "")
        return posts.filter(Q(title__icontains=q) | Q(content__icontains=q))

class PostDetail(DetailView):
    model = Post

class PostFormMixin(LoginRequiredMixin):
    """Shared settings for creating and editing posts."""

    model = Post
    fields = ["title", "content", "image"]


class PostCreate(PostFormMixin, CreateView):
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class OwnPostsMixin(LoginRequiredMixin):
    """Limit editing and deleting to the author's own posts."""

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)


class PostUpdate(OwnPostsMixin, PostFormMixin, UpdateView):
    pass


class PostDelete(OwnPostsMixin, DeleteView):
    success_url = "/"
