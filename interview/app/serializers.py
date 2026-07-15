from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Project, Task


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]


class ProjectSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    members = UserSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = "__all__"
    
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = [
            "created_by",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        project = attrs.get("project")
        assigned_to = attrs.get("assigned_to")
        request = self.context.get("request")
        if request and request.user not in project.members.all():
            raise serializers.ValidationError(
                "You are not a member of this project."
            )
        
        if assigned_to and assigned_to not in project.members.all():
            raise serializers.ValidationError(
                "Assigned user must be a member of the project."
            )

        return attrs