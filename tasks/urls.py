from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import TaskViewSet, RegisterAPIView

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='api-register'),
    path('login/', obtain_auth_token, name='api-login'),
    path('', include(router.urls)),
]
