from django.urls import path
from . import views

# app_name должен быть строкой и стоять ДО urlpatterns
app_name = 'basket'

urlpatterns = [
    path('', views.cart_view, name='cart_view'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('update/<int:item_id>/', views.update_cart_item, name='update_cart_item'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
    path('orders/edit/<int:order_id>/', views.edit_order, name='edit_order'),
    path('orders/cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
]