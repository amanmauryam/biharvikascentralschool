from django.shortcuts import render
from django.db.models import Prefetch
from app.models import GalleryCategory, GalleryImage,Notice,Blog,Blogcategory

# Create your views here.
 
def home(request):
    featured_images = GalleryImage.objects.filter(
            is_featured = True
        )[:3]
    featured_notices = Notice.objects.filter(
        is_featured=True
    )[:3]
    featured_blogs = Blog.objects.filter(
        is_featured=True
    )[:3]
    return render(request, 'pages/home.html', {'featured_images': featured_images, 'featured_notices': featured_notices, 'featured_blogs': featured_blogs}) 

def about(request):
    return render(request, 'pages/about.html')    


def academics(request):
    return render(request, 'pages/academics.html') 

def contact(request):
    return render(request, 'pages/contact.html') 

def facilities(request):
    return render(request, 'pages/facilities.html') 

def gallery(request):
    categories = (
    GalleryCategory.objects
    .filter(gallery__is_active=True)
    .distinct()
    .prefetch_related(
        Prefetch(
            "gallery",
            queryset=GalleryImage.objects.filter(is_active=True),
        )
    )
)
    return render(request, 'pages/gallery.html', {'categories': categories}) 

def notices(request):
    return render(request, 'pages/notices.html') 


def admissions(request):
    return render(request,'pages/admissions.html')


def blog(request):
    categories = (
        Blogcategory.objects
        .filter(blogs__is_active=True)
        .distinct()
        .prefetch_related(
            Prefetch(
                "blogs",
                queryset=Blog.objects.filter(is_active=True),
            )
        )
    )
    for category in categories:
        print(category.name)
    return render(request, 'pages/blog.html',{'categories': categories})


def blog_detail(request, slug):
    print(slug)
    return render(request, 'pages/blog_detail.html')