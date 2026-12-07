from django.shortcuts import render, get_object_or_404
from django.views.generic.base import TemplateView, RedirectView
from .models import Post
from django.views.generic import ListView,DetailView,FormView,CreateView,UpdateView,DeleteView
from .forms import ContactForm,PostForm
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin
from rest_framework.decorators import api_view
from rest_framework.response import Response


def indexview(request):
    return render(request, "index.html")


class IndexView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["name"] = "ali"
        context["posts"] = Post.objects.all()
        return context

class RedirectToMaktab(RedirectView):
    url = "https://maktabkhooneh.com"

    def get_redirect_url(self, *args, **kwargs):
        post = get_object_or_404(
            Post,
            pk=kwargs["pk"]
        )
        print(post)
        return super().get_redirect_url(*args, **kwargs)


class PostListView(PermissionRequiredMixin,LoginRequiredMixin,ListView):
    permission_required = 'blog.view_post'
    model = Post
    context_object_name = "posts"
    paginate_by = 4
    ordering = "-id"

    def get_queryset(self):
        posts = super().get_queryset()
        return posts.filter(status=True)


class PostDetailView(LoginRequiredMixin,DetailView):
    model = Post


# class PostCreateView(FormView):
#     template_name = 'contact.html'
#     form_class = PostForm
#     success_url = '/blog/post/'
 
#     def form_valid(self, form):
#         form.save()
#         return super().form_valid(form)


# class PostCreateView(CreateView):
#     model = Post
#     fields = [
#         "author",
#         "title",
#         "content",
#         "status",
#         "category",
#         "published_date",
#     ]
#     success_url = "/blog/post/"

class PostCreateView(LoginRequiredMixin,CreateView):
    model = Post
    form_class = PostForm
    success_url = "/blog/post/"

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostEditView(LoginRequiredMixin,UpdateView):
    model = Post
    form_class = PostForm
    success_url = '/blog/post/'

class PostDeleteView(LoginRequiredMixin,DeleteView):
    model = Post
    success_url = '/blog/post/'

 
