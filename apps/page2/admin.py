from django.contrib import admin

# Register your models here.
# core/admin.py

from django.contrib import admin
from .models import AboutUs,Service,ContactUs
admin.site.register(Service)
admin.site.register(ContactUs)
@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('title_white', 'title_red', 'heading')
    search_fields = ('title_white', 'title_red', 'heading')
    fieldsets = (
        ('Intro Section', {
            'fields': ('title_white', 'title_red', 'heading')
        }),
        ('Counters', {
            'fields': ('count_01_title', 'count_01', 'count_02_title', 'count_02')
        }),
        ('Call to Action', {
            'fields': ('button_text', 'button_url')
        }),
        ('Team Section', {
            'fields': ('team_section_title_1', 'team_section_title_2')
        }),
        ('Testimonials Section', {
            'fields': ('testimonial_section_title_1', 'testimonial_section_title_2')
        }),
        ('Clients Section', {
            'fields': ('client_section_title_1', 'client_section_title_2')
        }),
    )
