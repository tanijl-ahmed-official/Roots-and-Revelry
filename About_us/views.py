from django.shortcuts import render

# Create your views here.
def About_us(request):
    return render(request, 'about-us/about_us.html')