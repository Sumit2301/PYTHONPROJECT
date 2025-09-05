from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.SayHello, name='hello'),
    path('calculator/', views.calculator_view, name='calculator'),
    path('day1/', views.Day1, name='day1'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('success/', views.success, name='success'),
    path('dummy/', views.dummy, name='dummy'),
    path('products/', views.product_manager, name='product_manager'),
    path('products/edit/<int:pk>/', views.edit_product, name='edit_product'),
    path('products/delete/<int:pk>/', views.delete_product, name='delete_product'),
]