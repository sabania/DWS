from django.shortcuts import render, get_object_or_404
from .models import TeamMember, Service, FAQ


def home(request):
    services = Service.objects.all()[:3]
    return render(request, 'main/home.html', {'services': services})


def philosophie(request):
    return render(request, 'main/philosophie.html')


def team(request):
    members = TeamMember.objects.all()
    return render(request, 'main/team.html', {'members': members})


def kontakt(request):
    return render(request, 'main/kontakt.html')


def impressum(request):
    return render(request, 'main/impressum.html')


def anonymization(request):
    faqs = FAQ.objects.filter(service__slug='anonymization')
    return render(request, 'main/anonymization.html', {'faqs': faqs})


def dws_tool(request):
    return render(request, 'main/dws_tool.html')


def beratung(request):
    faqs = FAQ.objects.filter(service__slug='beratung')
    return render(request, 'main/beratung.html', {'faqs': faqs})


def faq_ano(request):
    faqs = FAQ.objects.filter(service__slug='anonymization')
    return render(request, 'main/faq_ano.html', {'faqs': faqs})
