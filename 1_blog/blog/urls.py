from django.urls import path
from . import views

urlpatterns = [
    path("", views.PostList.as_view()),
    path("signup/", views.SignUp.as_view()),
    path("post/new/", views.PostCreate.as_view()),
    path("post/<int:pk>/", views.PostDetail.as_view()),
    path("post/<int:pk>/edit/", views.PostUpdate.as_view()),
    path("post/<int:pk>/delete/", views.PostDelete.as_view()),
]
