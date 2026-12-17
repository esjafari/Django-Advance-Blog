from django.urls import path, include
from . import views
from django.views.generic import TemplateView
from django.views.generic.base import RedirectView

app_name = "blog"

"""
urlpatterns = [
    path("fbv-index", views.indexview, name="fbv-index"),
    path("cbv-index", views.indexview.as_view(),name="cbv-index"),
    path("go-to-index",RedirectView.as_view(pattern_view=’blog: cbv-index),
         name="redirect-to-index"),
]"""

# path(
#         "cbv-index",
#         TemplateView.as_view(template_name="index.html"),
#         name="cbv-index",extra_context= {"name":"ali"}
#     ),

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("post/", views.PostListView.as_view(), name="post-list"),
    path("post/<int:pk>/", views.PostDetailView.as_view(), name="post-detail"),
    path("post/create/", views.PostCreateView.as_view(), name="post-create"),
    path("post/<int:pk>/edit/", views.PostEditView.as_view(), name="post-edit"),
    path("post/<int:pk>/delete/", views.PostDeleteView.as_view(), name="post-delete"),
    path("api/v1/", include("blog.api.v1.urls")),
]
