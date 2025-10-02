from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from .models import Preventivo, Cliente

#da riga 7 a 22 testcase giovanna 2-10
class PreventivoTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(nome="Mario", cognome="Rossi", email="mario@example.com", telefono="123456789")
        self.preventivo = Preventivo.objects.create(cliente=self.cliente)

    def test_cambia_stato_avanzamento(self):
        self.preventivo.cambia_stato('inviato')
        self.assertEqual(self.preventivo.stato, 'inviato')
        self.preventivo.cambia_stato('accettato')
        self.assertEqual(self.preventivo.stato, 'accettato')

    def test_cambia_stato_torna_indietro_errore(self):
        self.preventivo.cambia_stato('inviato')
        with self.assertRaises(ValueError):
            self.preventivo.cambia_stato('bozza')
