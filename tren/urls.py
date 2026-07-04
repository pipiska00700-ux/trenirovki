from . import views
from django.urls import path
from django.utils.text import slugify

urlpatterns = [
    path('home/', views.raz, name='raz'),
    path('home/types/', views.home, name='home'),
    path('home/kalorii/', views.kalorii, name='kalorii'),
    path('home/feedback/', views.feedback, name='feedback'),
    path('home/done', views.done, name='done'),
    path('home/type/<slug:slug2>/', views.types, name='types'),
    path('home/about/<slug:slug>/', views.about, name='about'),
]
