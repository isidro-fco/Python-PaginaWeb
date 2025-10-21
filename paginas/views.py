from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class VistaPaginaDeInicio(TemplateView):
    template_name = 'home.html'

class VistaPaginaAcercaDe(TemplateView):
    template_name = "about.html"