from rest_framework import generics, mixins, permissions, viewsets
from .models import Task
from .serializers import RegisterSerializer, TaskSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

class TaskViewSet(mixins.ListModelMixin, mixins.CreateModelMixin,
                  mixins.UpdateModelMixin, mixins.DestroyModelMixin,
                  viewsets.GenericViewSet):
    serializer_class = TaskSerializer
    # query parameter -> ORM lookup
    FILTERS = {"status": "status", "priority": "priority", "search": "title__icontains"}
    permission_classes = [permissions.IsAuthenticated]
    http_method_names = ["get", "post", "put", "patch", "delete", "head", "options"]

    def get_queryset(self):
        tasks = Task.objects.filter(owner=self.request.user).order_by("due_date")
        for param, lookup in self.FILTERS.items():
            value = self.request.query_params.get(param)
            if value:
                tasks = tasks.filter(**{lookup: value})
        return tasks

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
