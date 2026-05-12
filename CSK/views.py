from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Captain(request):
    return HttpResponse('<h1>CSK Captain is MSDhoni<h1>')