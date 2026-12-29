from django.urls import path
from . import views

app_name = 'tours'

urlpatterns = [
    path('', views.home, name='home'),
    path('idioma/<str:lang_code>/', views.set_language_view, name='set_language'),
    path('destinos/', views.tour_list, name='tour_list'),
    path('destinos/<slug:slug>/', views.destination_detail, name='destination_detail'),
    path('tours/<slug:slug>/', views.tour_detail, name='tour_detail'),
    path('checkout/<str:booking_code>/', views.checkout, name='checkout'),
    path('checkout/<str:booking_code>/confirmacion/', views.checkout_confirmation, name='checkout_confirmation'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('llms.txt', views.llms_txt, name='llms_txt'),
    path('llms-full.txt', views.llms_full_txt, name='llms_full_txt'),
    path('api/tours.json', views.tours_json, name='tours_json'),
]
