from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('product/', views.product, name='product'),
    path('contact/', views.contact, name='contact')
]