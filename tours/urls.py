from django.urls import path
from . import views

app_name = 'tours'

urlpatterns = [
    path('', views.home, name='home'),
    path('destinos/', views.tour_list, name='tour_list'),
    path('tours/<slug:slug>/', views.tour_detail, name='tour_detail'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
]
