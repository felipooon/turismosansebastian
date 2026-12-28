from django.urls import path
from . import views

app_name = 'panel'

urlpatterns = [
    path('login/', views.panel_login, name='login'),
    path('logout/', views.panel_logout, name='logout'),
    path('', views.dashboard, name='dashboard'),
    path('agenda/nueva/', views.booking_create, name='booking_create'),
    path('agenda/<int:pk>/estado/', views.booking_status_update, name='booking_status'),
    path('tours/', views.tour_list_panel, name='tours'),
    path('tours/nuevo/', views.tour_create_panel, name='tour_create'),
    path('tours/<int:pk>/editar/', views.tour_edit_panel, name='tour_edit'),
    path('tours/<int:pk>/toggle/', views.tour_toggle_panel, name='tour_toggle'),
    path('destinos/', views.destinations_panel, name='destinations'),
    path('configuracion/', views.settings_panel, name='settings'),
]
