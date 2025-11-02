from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.get_products),
    path('search/', views.search_products),
    path('order/', views.create_order),
]
