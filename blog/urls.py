from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('article/<slug:slug>/', views.post_detail, name='post_detail'),

    path('category/<slug:slug>/', views.category_detail, name='category_detail'),

    path('search/', views.search_posts, name='search_posts'),

    path(
        'article/<slug:slug>/comment/',
        views.add_comment,
        name='add_comment'
    ),

    path(
        'author/<str:username>/',
        views.author_profile,
        name='author_profile'
    ),

    path(
        'write/',
        views.create_post,
        name='create_post'
    ),
    
    path(
    'article/<slug:slug>/edit/',
    views.edit_post,
    name='edit_post'
),

	path(
    'article/<slug:slug>/delete/',
    views.delete_post,
    name='delete_post'
),
]  