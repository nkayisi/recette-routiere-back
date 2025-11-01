from django.contrib import admin
from .models import Zone, Poste, Recette, Fraude, CheckingReceipt, AgentTerain


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ('nom', 'code', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('nom', 'code')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Poste)
class PosteAdmin(admin.ModelAdmin):
    list_display = ('nom', 'zone', 'responsable', 'is_active', 'created_at')
    list_filter = ('zone', 'is_active', 'created_at')
    search_fields = ('nom', 'adresse', 'email')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Informations Générales', {
            'fields': ('nom', 'description', 'zone', 'is_active')
        }),
        ('Contact', {
            'fields': ('adresse', 'telephone', 'email')
        }),
        ('Gestion', {
            'fields': ('responsable',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )

@admin.register(AgentTerain)
class AgentTerainAdmin(admin.ModelAdmin):
    list_display = ('user', 'poste', 'is_active', 'ID_agent', 'created_at')
    list_filter = ('poste', 'is_active', 'created_at')
    search_fields = ('user__first_name', 'user__last_name', 'ID_agent')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Informations Générales', {
            'fields': ('user', 'poste', 'is_active', 'ID_agent')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Recette)
class RecetteAdmin(admin.ModelAdmin):
    list_display = ('numero', 'poste', 'montant', 'created_at')
    list_filter = ('poste', 'created_at')
    search_fields = ('numero', 'immatriculation')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Informations Générales', {
            'fields': ('numero', 'poste', 'montant', 'poids_engin', 'type_recette')
        }),
        ('Détails Engin', {
            'fields': ('type_engin', 'categorie_engin', 'usage_engin', 'immatriculation')
        }),
        ('Description', {
            'fields': ('description',)
        }),
        ('Gestion', {
            'fields': ('agent',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(CheckingReceipt)
class CheckingReceiptAdmin(admin.ModelAdmin):
    list_display = ('id', 'recette', 'agent', 'poste', 'created_at')
    list_filter = ('poste', 'created_at')
    search_fields = ('recette__numero', 'notes')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Informations Générales', {
            'fields': ('recette', 'poste', 'agent')
        }),
        ('Détails', {
            'fields': ('notes',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Fraude)
class FraudeAdmin(admin.ModelAdmin):
    list_display = ('id', 'type_fraude', 'severite', 'statut')
    list_filter = ('type_fraude', 'severite', 'statut')
    search_fields = ('type_fraude', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Informations Générales', {
            'fields': ('type_fraude', 'description', 'severite', 'statut', 'localisation')
        }),
        ('Détails', {
            'fields': ('notes', 'contact')
        }),
        ('Gestion', {
            'fields': ('detecteur', 'investigateur', 'date_resolution')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )
