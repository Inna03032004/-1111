from django.shortcuts import render
from .models import Section, Characteristic

def index(request):
    sections = Section.objects.all()
    characteristics = Characteristic.objects.all()
    return render(request, 'mainapp/index.html', {
        'sections': sections,
        'characteristics': characteristics,
    })
# Create your views here.
