from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path('item/<int:item_id>/', views.item_detail, name='item_detail'),
    path('buy/<int:item_id>/', views.buy_now, name='buy_now'),
    path('order-success/', views.order_success, name='order_success'),
    path('claim_warranty/', views.claim_warranty, name='claim_warranty'),
]
