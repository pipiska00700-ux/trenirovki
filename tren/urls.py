from . import views
from django.urls import path
from django.utils.text import slugify

urlpatterns = [
    path('home/', views.home, name='home'),
    path('home/types/', views.types, name='types'),
    path('home/kalorii/', views.kalorii, name='kalorii'),
    path('home/feedback/', views.feedback, name='feedback'),
    path('home/done', views.done, name='done'),
    path('home/o_type/<slug:slug2>/', views.o_type, name='o_type'),
    path('home/about/<slug:slug>/', views.about, name='about'),
    path('home/kalori/', views.kalori, name='kalori'),
]
