from django.shortcuts import render

# riga 5-32 Lorenzo 02/10

from django.shortcuts import render
from django.http import HttpResponse
from weasyprint import HTML
from django.template.loader import render_to_string
import tempfile

def genera_preventivo_pdf(request):
    # Dati d'esempio, in pratica prendili dal database o da request
    context = {
        'cliente_nome': 'Mario Rossi',
        'data_preventivo': '2025-10-02',
        'preventivo_items': [
            {'descrizione': 'Servizio A', 'prezzo': 100},
            {'descrizione': 'Servizio B', 'prezzo': 150},
        ],
        'totale': 250,
    }
    # Renderizza template in stringa HTML
    html_string = render_to_string('preventivo_template.html', context)
    # Usa WeasyPrint per convertire in PDF
    html = HTML(string=html_string)
    result = html.write_pdf()

    # Crea risposta Http con content-type PDF per download inline o attachment
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="preventivo.pdf"'
    response.write(result)
    return response

#Ciao