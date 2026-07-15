from django.contrib.auth.models import User
from rest_framework import generics, permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .permissions import IsProjectOwnerOrReadOnly, IsProjectMember
from .models import Project, Task
from .serializers import (
    RegisterSerializer,
    ProjectSerializer,
    TaskSerializer,
)

# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return Project.objects.filter(members=self.request.user)

    def perform_create(self, serializer):
        project = serializer.save(owner=self.request.user)
        project.members.add(self.request.user)

    @action(detail=True, methods=["post"])
    def add_member(self, request):
        project = self.get_object()

        user_id = request.data.get("user_id")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        project.members.add(user)

        return Response({"message": "Member added successfully"})
    
    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsProjectOwnerOrReadOnly()]
        return [permissions.IsAuthenticated()]


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(project__members=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_permissions(self):
        if self.action in [
            "retrieve",
            "update",
            "partial_update",
            "destroy",
        ]:
            return [IsProjectMember()]
        return [permissions.IsAuthenticated()]