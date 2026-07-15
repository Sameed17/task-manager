from rest_framework.permissions import BasePermission


class IsProjectOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, obj):
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        return obj.owner == request.user


class IsProjectMember(BasePermission):
    def has_object_permission(self, request, obj):
        return request.user in obj.project.members.all()