from django.core.checks import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Prefetch
from app.models import GalleryCategory, GalleryImage, Lead,Notice,Blog,Blogcategory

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
    if request.method == 'POST':
            parent_name = request.POST.get('parentName')
            phone_number = request.POST.get('phone')
            student_name = request.POST.get('studentName')
            class_applying = request.POST.get('classApplying')
            message = request.POST.get('message')
            Lead.objects.create(
                parent_name=parent_name,
                phone=phone_number,
                student_name=student_name,
                student_applied_for=class_applying,
                message=message
            )
            return redirect('contact')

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
    notices = Notice.objects.all().order_by('-created_at')
    return render(request, 'pages/notices.html', {'notices': notices}) 


def admissions(request):
    if request.method == 'POST':
        parent_name = request.POST.get('parentName')
        phone_number = request.POST.get('phone')
        student_name = request.POST.get('studentName')
        class_applying = request.POST.get('classApplying')
        message = request.POST.get('message')
        Lead.objects.create(
            parent_name=parent_name,
            phone=phone_number,
            student_name=student_name,
            student_applied_for=class_applying,
            message=message
        )
        return redirect('admissions')
    return render(request,'pages/admissions.html')

def robots_txt(request):
    return render(request, "robots.txt", content_type="text/plain")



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
    
    return render(request, 'pages/blog.html',{'categories': categories})


def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    return render(request, 'pages/blog_detail.html', {'blog': blog})