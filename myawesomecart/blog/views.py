from django.shortcuts import render
from django.http import HttpResponse

from blog.models import BlogPost

# Create your views here.
def index(request):
    blogs = BlogPost.objects.all()
    return render(request, 'blog/index.html',{'blogs':blogs})

def blogpost(request,id):
    post = BlogPost.objects.filter(post_id=id)[0]
    return render(request, 'blog/blogpost.html',{'post':post})