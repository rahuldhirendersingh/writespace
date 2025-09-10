from django.urls import path

from . import views

urlpatterns = [
    path('', views.show_blogs, name='show_blogs'),
    path('<int:blog_id>/', views.blog_details, name='blog_detail'),
]
