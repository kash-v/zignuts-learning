from rest_framework import generics, mixins, permissions, viewsets
from .models import Task
from .serializers import RegisterSerializer, TaskSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

class TaskViewSet(mixins.ListModelMixin, mixins.CreateModelMixin,
                  mixins.UpdateModelMixin, mixins.DestroyModelMixin,
                  viewsets.GenericViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "post", "put", "patch", "delete", "head", "options"]

    def get_queryset(self):
        tasks = Task.objects.filter(owner=self.request.user).order_by("due_date")
        params = self.request.query_params
        if params.get("status"):
            tasks = tasks.filter(status=params["status"])
        if params.get("priority"):
            tasks = tasks.filter(priority=params["priority"])
        if params.get("search"):
            tasks = tasks.filter(title__icontains=params["search"])
        return tasks

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
