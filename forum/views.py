from django.shortcuts import render, get_object_or_404, redirect
from .models import ForumPost, Comment
from django.contrib.auth.decorators import login_required
from django.utils import timezone


# Create your views here.

# Forum homepage with all posts
@login_required
def forum_home(request):
    posts = ForumPost.objects.all().order_by('-id')
    return render(request, 'forum/forum_home.html', {'posts': posts})

# View a specific post and its comments
@login_required
def forum_post_detail(request, post_id):
    post = get_object_or_404(ForumPost, id=post_id)
    comments = post.comments.all().order_by('-created_at')
    return render(request, 'forum/forum_post_detail.html', {'post': post, 'comments': comments})

# Create a new forum post
@login_required
def create_post(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        ForumPost.objects.create(author=request.user, title=title, content=content)
        return redirect('forum_home')
    return render(request, 'forum/create_post.html')

# Add a comment to a post
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(ForumPost, id=post_id)
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )
        return redirect('forum_post_detail', post_id=post.id)
    
    return render(request, 'forum/add_comment.html', {'post': post})

