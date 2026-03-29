from django.contrib import admin

from .models import Interaction


@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):

    list_display = ['customer', 'type', 'date', 'created_at']
    search_fields = ['customer__first_name', 'customer__last_name']
    list_filter = ['type']
    ordering = ['-date']
    readonly_fields = ['uuid', 'created_at', 'updated_at']
