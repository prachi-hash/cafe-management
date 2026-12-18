from django.urls import path
from . import views

app_name = 'cafe'

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path('delete/<int:pk>/', views.item_delete, name='item_delete'),
]