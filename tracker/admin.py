from django.contrib import admin
from .models import DeerSighting


@admin.register(DeerSighting)
class DeerSightingAdmin(admin.ModelAdmin):
    list_display = ['location', 'date_time', 'gender', 'estimated_age']
    list_filter = ['gender', 'date_time']
    search_fields = ['location', 'description', 'notes']
    readonly_fields = ['date_time', 'ai_analysis']
    fieldsets = (
        ('Basic Information', {
            'fields': ('location', 'date_time', 'gender', 'estimated_age')
        }),
        ('Details', {
            'fields': ('description', 'notes')
        }),
        ('AI Analysis', {
            'fields': ('ai_analysis',),
            'classes': ('collapse',)
        }),
    )

