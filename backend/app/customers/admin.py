from django.contrib import admin

from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = ['first_name', 'last_name', 'company', 'representative', 'birth_date', 'created_at']
    search_fields = ['first_name', 'last_name']
    list_filter = ['company', 'representative']
    ordering = ['-created_at']
    readonly_fields = ['uuid', 'created_at', 'updated_at']
