from django.contrib import admin
from .models import CafeItem


@admin.register(CafeItem)
class CafeItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')