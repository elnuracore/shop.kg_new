from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('review/delete/<int:review_id>/', views.delete_review, name='delete_review'),
    path('search/', views.product_list, name='search'),
]
