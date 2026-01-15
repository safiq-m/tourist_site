from django.urls import path
from . import views

urlpatterns = [
    path('', views.destination_list, name='destination_list'),
    path('add/', views.destination_create, name='destination_add'),
    path('edit/<int:pk>/', views.destination_update, name='destination_edit'),
    path('delete/<int:pk>/', views.destination_delete, name='destination_delete'),
]
