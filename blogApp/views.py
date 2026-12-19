from django.http import HttpResponse
from django.shortcuts import render


def status(request):
    return HttpResponse("Travel blog is online", content_type="text/plain")


def home(request):
    return render(request, "blogApp/home.html")


def destinations(request):
    return render(request, "blogApp/destinations.html")


def travel_tips(request):
    return render(request, "blogApp/travel_tips.html")