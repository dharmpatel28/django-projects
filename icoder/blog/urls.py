from django.contrib import admin
from django.urls import path,include
from .import views

urlpatterns = [
    path('postcomment', views.postcomment, name='postcomment'), #api to post a comment

    path('', views.bloghome, name='bloghome'),
    path('<str:slug>', views.blogpost, name='blogpost'),
   
]