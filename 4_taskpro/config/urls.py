from django.urls import include, path
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenObtainPairView
from tasks.views import RegisterView

urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html")),
    path("api/register/", RegisterView.as_view()),
    path("api/login/", TokenObtainPairView.as_view()),
    path("", include("tasks.urls")),
]
