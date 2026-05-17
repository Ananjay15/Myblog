from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from blog.models import *
from blog.form import *


# Create your views here.
def blog_index(request):
    posts = Post.objects.all().order_by("-created_on")
    context = {
        "posts": posts,
    }    
    return render(request,"index.html",context)

def blog_category(request, category):
    posts = Post.objects.filter(
         categories__name__iexact=category
        ).order_by("-created_on")
    context = {
        "category" : category,
        "posts" : posts
    }
    return render(request,"category.html",context)

def blog_article(request, pk):
    post = Post.objects.get(pk=pk)
    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post = post
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)
    comments = Comment.objects.filter(post=post)
    
    context = {
        "post" : post,
        "comments" : comments,
        "form" : CommentForm(),
    }
    return render(request,"article.html",context)

def blog_post(request):
    if request.method == "POST":
        form = PostBlog(request.POST,request.FILES)
        if form.is_valid():
            post = Post(
                title = form.cleaned_data["title"],
                body = form.cleaned_data["body"],
            )
            if form.cleaned_data['image_file']:
                post.image_file = form.cleaned_data["image_file"]
           
            post.save()
            post.categories.set(form.cleaned_data["category"])
            return redirect('blog_index')
        
    else:
        form = PostBlog()
    context = {
            "form" : PostBlog(),
        }
    return render(request,"addblog.html",context)    