from django.shortcuts import render

# Create your views here.
def Popular(request):
    return render(request, 'popular/popular.html')

def Newsletter(request):
    return render(request, 'others/newsletter.html')

def Information(request):
    return render(request, 'others/information.html')