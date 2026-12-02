from django.urls import path
from . import views
urlpatterns = [
    path('', views.order, name='order'),
    path('return/', views.order_returns, name='return_order')
]
