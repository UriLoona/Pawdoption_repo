from django.urls import path
from .views import (HomePageView, AboutPageView, A_PostListView,
                    A_PostDetailView, A_PostCreateView, A_PostUpdateView,
                    A_PostDeleteView, approve_post, activity_logs)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('animalpost/', A_PostListView.as_view(), name='animalpost'),
    path('animalpost/<int:pk>', A_PostDetailView.as_view(), name='animalpost_detail'),
    path('animalpost/create', A_PostCreateView.as_view(), name='animalpost_create'),
    path('animalpost/<int:pk>/edit', A_PostUpdateView.as_view(), name='animalpost_update'),
    path('animalpost/<int:pk>/delete', A_PostDeleteView.as_view(), name='animalpost_delete'),
    path('animalpost/<int:pk>/approve/', approve_post, name='animalpost_approve'),
    path('logs/', activity_logs, name='activity_logs'),
]