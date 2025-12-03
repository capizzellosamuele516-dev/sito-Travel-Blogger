from django.shortcuts import render, get_object_or_404
from .models import Destination, Post, Category


def home(request):
    featured_destinations = Destination.objects.filter(is_featured=True)[:5]
    featured_posts = Post.objects.filter(is_featured=True).order_by('-published_at')[:5]

    context = {
        'featured_destinations': featured_destinations,
        'featured_posts': featured_posts,
    }
    return render(request, 'blog/home.html', context)


def destinations(request):
    destinations = Destination.objects.all()
    return render(request, 'blog/destinations.html', {'destinations': destinations})


def destination_detail(request, slug):
    destination = get_object_or_404(Destination, slug=slug)
    return render(request, 'blog/destination_detail.html', {'destination': destination})


def blog_list(request):
    posts = Post.objects.all().order_by('-published_at')
    return render(request, 'blog/blog_list.html', {'posts': posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})


def about(request):
    return render(request, 'blog/about.html')

def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = category.posts.all().order_by('-published_at')

    context = {
        'category': category,
        'posts': posts
    }
    return render(request, 'blog/category_detail.html', context)

from .models import Destination, Post, Category  # l'hai già

def gallery(request):
    # Prendiamo tutte le destinazioni che hanno un'immagine
    destinations = Destination.objects.exclude(image__isnull=True).exclude(image__exact="")

    context = {
        "destinations": destinations,
    }
    return render(request, "blog/gallery.html", context)

def map_view(request):
    destinations = Destination.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
    return render(request, "blog/map.html", {"destinations": destinations})



