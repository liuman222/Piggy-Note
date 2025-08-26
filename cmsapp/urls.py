from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('items/<slug:slug>/', views.item_detail, name='item_detail'),
    path('categories/<slug:slug>/', views.category_items, name='category_items'),
]