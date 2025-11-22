from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView,DeleteView,DetailView,ListView,UpdateView
from . models import *

# Create your views here.

# fuction for the landing page
def Home(request):
    return render(request,'index.html')

#CBV for creating new Post
class createPost(CreateView):
    model=blogPost
    fields=['title','content']
    template_name='createPost.html'
    success_url=reverse_lazy('list-posts')

class Post(ListView):
    model=blogPost
    template_name='postList.html'
    ordering=['-created_at']

class postDetail(DetailView):
    model=blogPost    
    template_name='postdetail.html'  
    context_object_name='post'      

class updatePost(UpdateView):
    model=blogPost
    fields=['title','content']
    template_name='createPost.html'    
    success_url=reverse_lazy('list-posts')

class deletePost(DeleteView):
    model=blogPost
    template_name='delete-post.html'    
    context_object_name='pt'
    success_url=reverse_lazy('list-posts')