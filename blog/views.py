from django.shortcuts import render, get_object_or_404, redirect
# Create your views here.
from django.contrib.auth.models import User
from .models import Post, Category, Comment
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.utils import timezone
from django.views.decorators.http import require_POST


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

    context = {
        'author': author,
        'posts': posts,
    }

    return render(request, 'blog/author_profile.html', context)
    
    
@login_required
def create_post(request):

    categories = Category.objects.all()

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        category_id = request.POST.get('category')
        image = request.FILES.get('image')
        action = request.POST.get('action')

        if not title or not content or not category_id:
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'blog/create_post.html', {
                'categories': categories,
            })

        category = get_object_or_404(Category, id=category_id)

        slug = slugify(title)

        if not slug:
            slug = 'article'

        original_slug = slug
        counter = 1

        while Post.objects.filter(slug=slug).exists():
            slug = f'{original_slug}-{counter}'
            counter += 1

        status = 'published' if action == 'publish' else 'draft'

        post = Post.objects.create(
            title=title,
            slug=slug,
            content=content,
            image=image,
            category=category,
            author=request.user,
            status=status,
            published_at=timezone.now(),
        )

        if status == 'published':
            messages.success(request, 'Your article has been published!')
            return redirect('post_detail', slug=post.slug)

        messages.success(request, 'Your article has been saved as a draft.')
        return redirect('create_post')

    return render(request, 'blog/create_post.html', {
        'categories': categories,
    })	
    
    
@login_required
def edit_post(request, slug):

    if request.user.is_staff or request.user.is_superuser:
        posts = Post.objects.all()
    else:
        posts = Post.objects.filter(author=request.user)

    post = get_object_or_404(posts, slug=slug)

    categories = Category.objects.all()

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        category_id = request.POST.get('category')
        image = request.FILES.get('image')
        action = request.POST.get('action')

        if not title or not content or not category_id:
            messages.error(request, 'Please fill in all required fields.')

            return render(request, 'blog/edit_post.html', {
                'post': post,
                'categories': categories,
            })

        category = get_object_or_404(Category, id=category_id)

        post.title = title
        post.content = content
        post.category = category

        if image:
            post.image = image

        if action == 'publish':
            post.status = 'published'
            if not post.published_at:
                post.published_at = timezone.now()
        elif action == 'draft':
            post.status = 'draft'

        post.save()

        messages.success(request, 'Your article has been updated!')

        return redirect('post_detail', slug=post.slug)

    return render(request, 'blog/edit_post.html', {
        'post': post,
        'categories': categories,
    })


@login_required
@require_POST
def delete_post(request, slug):

    if request.user.is_staff or request.user.is_superuser:
        posts = Post.objects.all()
    else:
        posts = Post.objects.filter(author=request.user)

    post = get_object_or_404(posts, slug=slug)

    post.delete()

    messages.success(request, 'Your article has been deleted!')

    return redirect('home')	