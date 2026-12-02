from django.urls import path
from . import views
urlpatterns = [
    path('', views.Offer, name='offer'),
    path('menus/', views.Menu, name='menus'),
    path('reservation/', views.Reservation, name='reservation'),
]
