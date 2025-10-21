from django.urls import path
from .views import VistaPaginaDeInicio, VistaPaginaAcercaDe

urlpatterns = [
    path('', VistaPaginaDeInicio.as_view(), name='home'),
    path('about/', VistaPaginaAcercaDe.as_view(), name="about"),
]