from django.shortcuts import render

# Create your views here.
def Offer(request):
    return render(request, 'offer/offer.html')

def Menu(request):
    return render(request, 'menus/menus.html')

def Reservation(request):
    return render(request, 'reservation/reservation.html')