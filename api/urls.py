from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet
from home.views import Human

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'human', Human, basename='human')

urlpatterns = [
    path('', include(router.urls)),
]
