from django.urls import path
from . import api_views

app_name = 'cafe_api'

urlpatterns = [
    path('items/', api_views.CafeItemListCreateAPIView.as_view(), name='item-list-create'),
    path('items/<int:pk>/', api_views.CafeItemDetailAPIView.as_view(), name='item-detail'),
]