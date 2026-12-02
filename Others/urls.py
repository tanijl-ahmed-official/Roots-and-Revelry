from django.urls import path
from . import views
urlpatterns = [
    path('popular-food/', views.Popular, name='popular'),
    path('newsletter/', views.Newsletter, name='newsletter'),
    path('information/', views.Information, name='information'),
]
