from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),
    path('philosophie/', views.philosophie, name='philosophie'),
    path('team/', views.team, name='team'),
    path('kontakt/', views.kontakt, name='kontakt'),
    path('impressum/', views.impressum, name='impressum'),
    path('anonymization/', views.anonymization, name='anonymization'),
    path('dws-tool/', views.dws_tool, name='dws_tool'),
    path('beratung/', views.beratung, name='beratung'),
    path('FAQ_ano/', views.faq_ano, name='faq_ano'),
]
