from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/',views.about,name='about'),
    path('academics/',views.academics,name='academics'),
    path('contact/',views.contact,name='contact'),
    path('facilities/',views.facilities,name='facilities'),
    path('gallery/',views.gallery,name='gallery'),
    path('notices/',views.notices,name='notices'),
    path('admissions/',views.admissions,name='admissions')
]