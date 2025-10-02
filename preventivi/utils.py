
# inizio  modifica 02/10/2025 nicola marella


from django.core.mail import send_mail, EmailMessage
from django.template.loader import render_to_string
from django.utils.html import strip_tags
import os

from negozio_cucine.settings import DEFAULT_FROM_EMAIL

def invia_email_conferma_appuntamento(cliente, appuntamento):
    subject = 'Conferma Prenotazione Appuntamento'
    html_message = render_to_string('emails/conferma_appuntamento.html', {'cliente': cliente, 'appuntamento': appuntamento})
    plain_message = strip_tags(html_message)
    from_email = DEFAULT_FROM_EMAIL
    to = cliente.email
    send_mail(subject, plain_message, from_email, [to], html_message=html_message)

def invia_email_preventivo_con_pdf(cliente, preventivo, file_pdf_path):
    subject = 'Il tuo Preventivo Cucine'
    from_email = DEFAULT_FROM_EMAIL
    to = cliente.email

    message = render_to_string('emails/invio_preventivo.html', {'cliente': cliente, 'preventivo': preventivo})
    email = EmailMessage(subject, message, from_email, [to])

    # Aggiunge allegato PDF
    if os.path.exists(file_pdf_path):
        email.attach_file(file_pdf_path)

    email.send()


#Fine modifica 02/10/2025 nicola marella 