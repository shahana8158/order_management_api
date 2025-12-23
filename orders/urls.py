from django.urls import path
from .views import (
    CustomerListCreateView,
    ProductListCreateView,
    OrderListCreateView,
    OrderDetailView,
)

urlpatterns = [
 
    path('customers/', CustomerListCreateView.as_view()),
    path('products/', ProductListCreateView.as_view()),
    path('orders/', OrderListCreateView.as_view()),
    path('orders/<int:pk>/', OrderDetailView.as_view()),
]
