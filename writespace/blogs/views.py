from django.shortcuts import render, get_object_or_404
from .models import Blog

# Create your views here.

def show_blogs(request):
    blogs = Blog.objects.all()
    return render(request, "blogs/show_blogs.html", {'blogs':blogs})

def blog_details(request, blog_id):
    blog = get_object_or_404(Blog, pk=blog_id)
    return render(request, "blogs/blog_details.html", {'blog':blog})

