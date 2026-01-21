from django.urls import path
from .views import OrderListViews

urlpatterns = [
    path('orders', OrderListViews.as_view()),
]