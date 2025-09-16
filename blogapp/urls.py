from django.urls import path
from blogapp import views

urlpatttern = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]