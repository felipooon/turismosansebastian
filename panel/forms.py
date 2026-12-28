from django import forms
from tours.models import BookingInquiry, Destination, SiteSettings, Tour


class PanelTourForm(forms.ModelForm):
    class Meta:
        model = Tour
        fields = [
            'title', 'destination', 'price_from', 'duration',
            'departure_point', 'short_description', 'description',
            'includes', 'not_includes', 'itinerary',
            'image', 'image_url', 'seo_title', 'seo_description',
            'is_featured', 'is_active', 'order',
        ]
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 2}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'includes': forms.Textarea(attrs={'rows': 3}),
            'not_includes': forms.Textarea(attrs={'rows': 3}),
            'itinerary': forms.Textarea(attrs={'rows': 4}),
        }


class PanelBookingForm(forms.ModelForm):
    class Meta:
        model = BookingInquiry
        fields = ['tour', 'full_name', 'email', 'phone', 'travel_date', 'adults', 'children', 'status', 'notes']
        widgets = {
            'travel_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class PanelDestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['name', 'summary', 'seo_title', 'seo_description', 'order', 'is_active']
        widgets = {'summary': forms.Textarea(attrs={'rows': 2})}


class PanelSiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = [
            'site_name', 'tagline', 'meta_description', 'phone',
            'whatsapp_number', 'email', 'address', 'years_experience',
            'logo_url', 'hero_image_url', 'about_image_url', 'about_bg_url',
        ]
        widgets = {'meta_description': forms.Textarea(attrs={'rows': 2})}
