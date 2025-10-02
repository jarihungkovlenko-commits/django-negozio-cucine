from django.contrib import admin
from .models import Preventivo, VocePreventivo

class VocePreventivoInline(admin.TabularInline):
    model = VocePreventivo
    extra = 1
    fields = ['prodotto', 'quantita', 'prezzo_unitario_finale', 'get_totale_formattato', 'note']
    readonly_fields = ['get_totale_formattato']
    
    def get_totale_formattato(self, obj):
        """Mostra il totale della voce nell'inline"""
        if obj.id:
            return obj.get_totale_formattato()
        return "€ 0,00"
    get_totale_formattato.short_description = "Totale Voce"

@admin.register(Preventivo)
class PreventivoAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'data_creazione', 'stato', 'get_numero_voci', 'get_totale_formattato']
    list_filter = ['stato', 'data_creazione']
    search_fields = ['cliente__nome', 'cliente__cognome']
    readonly_fields = ['data_creazione', 'get_totale_formattato', 'get_numero_voci']
    inlines = [VocePreventivoInline]
    
    fieldsets = (
        ('Informazioni Cliente', {
            'fields': ('cliente',)
        }),
        ('Dettagli Preventivo', {
            'fields': ('stato', 'note')
        }),
        ('Riepilogo', {
            'fields': ('data_creazione', 'get_numero_voci', 'get_totale_formattato'),
            'classes': ('collapse',)
        }),
    )
    
    def get_totale_formattato(self, obj):
        return obj.get_totale_formattato()
    get_totale_formattato.short_description = "Totale Preventivo"
    
    def get_numero_voci(self, obj):
        return obj.get_numero_voci()
    get_numero_voci.short_description = "N° Voci"

@admin.register(VocePreventivo)
class VocePreventivoAdmin(admin.ModelAdmin):
    list_display = ['preventivo', 'prodotto', 'quantita', 'prezzo_unitario_finale', 'get_totale_formattato']
    list_filter = ['preventivo__stato']
    
    def get_totale_formattato(self, obj):
        return obj.get_totale_formattato()
    get_totale_formattato.short_description = "Totale"
