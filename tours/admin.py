from django.contrib import admin
from .models import BookingInquiry, Destination, SiteSettings, Tour

admin.site.site_header = 'Turismo San Sebastián — Panel Autoadministrable'
admin.site.site_title = 'Admin Turismo San Sebastián'
admin.site.index_title = 'Gestión de Tours, Destinos y Reservas'


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'phone', 'email', 'years_experience')


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'price_from', 'duration', 'is_featured', 'is_active', 'order')
    list_filter = ('destination', 'is_featured', 'is_active')
    list_editable = ('price_from', 'is_featured', 'is_active', 'order')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'short_description', 'description')
    fieldsets = (
        ('Información Principal', {
            'fields': ('title', 'slug', 'destination', 'price_from', 'duration', 'departure_point', 'order', 'is_featured', 'is_active')
        }),
        ('Contenido del Tour', {
            'fields': ('short_description', 'description', 'includes', 'not_includes', 'itinerary')
        }),
        ('Imágenes', {
            'fields': ('image', 'image_url')
        }),
        ('SEO (Buscadores)', {
            'fields': ('seo_title', 'seo_description'),
            'classes': ('collapse',),
        }),
    )


@admin.register(BookingInquiry)
class BookingInquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'tour', 'travel_date', 'adults', 'children', 'phone', 'status', 'created_at')
    list_filter = ('status', 'tour', 'created_at')
    list_editable = ('status',)
    search_fields = ('full_name', 'email', 'phone')
    readonly_fields = ('created_at',)
