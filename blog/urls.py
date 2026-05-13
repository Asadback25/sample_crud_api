from django.urls import path
from .views import BlogListViews, BlogDetailViews

urlpatterns = [
    path('', BlogListViews.as_view()),
    path('<str:pk>/', BlogDetailViews.as_view()),
]