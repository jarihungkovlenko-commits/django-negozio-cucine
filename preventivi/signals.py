
# da riga 2 a 12 giovanna 2-12
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import VocePreventivo, Preventivo

@receiver([post_save, post_delete], sender=VocePreventivo)
def aggiorna_totale_preventivo(sender, instance, **kwargs):
    preventivo = instance.preventivo
    totale = sum(v.quantita * v.prezzo_unitario_finale for v in preventivo.voci.all())
    preventivo.totale_stimato = totale
    preventivo.save()
