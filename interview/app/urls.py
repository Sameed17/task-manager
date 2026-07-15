from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RegisterView,
    ProjectViewSet,
    TaskViewSet,
)

router = DefaultRouter()

router.register("projects", ProjectViewSet, basename="projects")
router.register("tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("", include(router.urls)),
]