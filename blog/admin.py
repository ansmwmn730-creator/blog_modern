from django.contrib import admin

# Register your models here.
from .models import Category, Post, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'category',
        'status',
        'published_at',
    )

    list_filter = ('status', 'category', 'published_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}

    date_hierarchy = 'published_at'
    ordering = ('-published_at',)
    
    
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = ('name', 'post', 'created_at', 'active')

    list_filter = ('active', 'created_at')

    search_fields = ('name', 'email', 'body')

    list_editable = ('active',)