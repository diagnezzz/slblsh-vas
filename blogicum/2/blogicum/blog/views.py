from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


FEED_POST_LIMIT = 5


def published_posts():
    return Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    ).select_related('author', 'category', 'location')


def index(request):
    post_list = published_posts()[:FEED_POST_LIMIT]
    return render(request, 'blog/index.html', {'post_list': post_list})


def post_detail(request, id):
    post = get_object_or_404(published_posts(), pk=id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    post_list = published_posts().filter(category=category)
    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': post_list},
    )
