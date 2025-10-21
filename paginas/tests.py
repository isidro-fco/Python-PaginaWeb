from django.test import TestCase
from django.test import SimpleTestCase
from django.urls import reverse

# Create your tests here.
class PruebaPaginaInicio(SimpleTestCase):
    def test_la_url_existe_en_la_ubicacion_correcta(self):
        respuesta = self.client.get('/')
        self.assertEqual(respuesta.status_code,200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse('home'))
        self.assertEqual(respuesta.status_code,200)
    
    def test_nombre_correcto_de_la_plantilla(self):
        respuesta = self.client.get(reverse("home"))
        self.assertTemplateUsed(respuesta, "home.html")

    def test_contenido_de_la_plantilla(self):
        respuesta = self.client.get(reverse("home"))
        self.assertContains(respuesta, "<h1>Pagina de inicio</h1>")

class PruebaPaginaAcercaDe(SimpleTestCase):
    def test_codigo_de_estado_de_about(self):
        respuesta = self.client.get('/about/')
        self.assertEqual(respuesta.status_code, 200)

    def test_url_disponible_por_nombre(self):
        respuesta = self.client.get(reverse('about'))
        self.assertEqual(respuesta.status_code,200)

    def test_nombre_correcto_de_la_plantilla(self):
        respuesta = self.client.get(reverse("about"))
        self.assertTemplateUsed(respuesta, "about.html")

    def test_contenido_de_la_plantilla(self):
        respuesta = self.client.get(reverse("about"))
        self.assertContains(respuesta, "<h1> Pagina Acerca de</h1>")
