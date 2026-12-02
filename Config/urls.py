from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Home.urls')),
    path('about-us/', include('About_us.urls')),
    path('auth/', include('Authentication.urls')),
    path('contact-us/', include('Contact.urls')),
    path('event/', include('Event.urls')),
    path('offer/', include('Offer.urls')),
    path('order/', include('Order.urls')),
    path('others/', include('Others.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)