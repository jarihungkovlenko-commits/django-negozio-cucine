from django.urls import path
from . import views

urlpatterns = [
    path('prodotti/', views.catalogo_prodotti, name='catalogo'),
    path('prodotti/<slug:slug>/', views.dettaglio_prodotto, name='dettaglio_prodotto'),
]
