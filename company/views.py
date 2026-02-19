from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request,'index.html')
def venue(request):
    return render(request,'venue.html')
def contact(request):
    return render(request,'contact.html')
def privacy(request):
    return render(request,'privacy.html')
def terms(request):
    return render(request,'terms.html')
def buy_tickets(request):
    return render(request,'buy-tickets.html')
def speaker_details(request):
    return render(request,'speaker-details.html')
def not_found(request):
    return render(request,'404.html')