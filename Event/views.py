from django.shortcuts import render

# Create your views here.
def Event(request):
    return render(request, 'event/event.html')

def Video(request):
    return render(request, 'event/videos.html')