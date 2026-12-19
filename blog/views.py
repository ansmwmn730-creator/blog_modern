from django.shortcuts import render, get_object_or_404, redirect
# Create your views here.
from django.contrib.auth.models import User
from .models import Post, Category, Comment
from django.db.models import Q
from django.core.paginator import Paginator


def home(request):
    posts = Post.objects.filter(status='published')
    categories = Category.objects.all()

    featured_post = posts.first()
    recent_posts = posts[1:]


    context = {
        'featured_post': featured_post,
        'recent_posts': recent_posts,
        'categories': categories,
    }

    return render(request, 'blog/home.html', context)
    
def post_detail(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id)[:3]

    context = {
        'post': post,
        'related_posts': related_posts,
    }

    return render(request, 'blog/post_detail.html', context)
    
def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)

    posts = Post.objects.filter(
        category=category,
        status='published'
    )

    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'posts': page_obj,
        'page_obj': page_obj,
    }

    return render(request, 'blog/post_list.html', context)
    
def search_posts(request):
    query = request.GET.get('q', '').strip()

    posts = Post.objects.filter(
        status='published'
    ).filter(
        Q(title__icontains=query) |
        Q(content__icontains=query)
    ) if query else Post.objects.none()

    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'posts': page_obj,
        'page_obj': page_obj,
        'query': query,
    }

    return render(request, 'blog/post_list.html', context)
    
def add_comment(request, slug):

    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        body = request.POST.get('body', '').strip()

        if name and email and body:

            Comment.objects.create(
                post=post,
                name=name,
                email=email,
                body=body
            )

    return redirect('post_detail', slug=post.slug)
    
def author_profile(request, username):
    author = get_object_or_404(User, username=username)

    posts = author.posts.filter(status='published')

    return render(request, 'blog/author_profile.html', {
        'author': author,
        'posts': posts,
    })
    
def author_profile(request, username):
    author = get_object_or_404(User, username=username)

    posts = author.posts.filter(status='published')

    context = {
        'author': author,
        'posts': posts,
    }

    return render(request, 'blog/author_profile.html', context)