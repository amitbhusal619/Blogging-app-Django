from django.urls import path
from .views import PostListCreateView, LikePostView, RegisterView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('posts/', PostListCreateView.as_view()),
    path('posts/<int:post_id>/like/', LikePostView.as_view()),
]