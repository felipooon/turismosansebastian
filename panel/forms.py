from django import forms
from tours.models import BookingInquiry, Destination, SiteSettings, Tour


class PanelTourForm(forms.ModelForm):
    class Meta:
        model = Tour
        fields = [
            'title', 'destination', 'price_from', 'child_price', 'duration',
            'departure_point', 'short_description', 'description',
            'includes', 'not_includes', 'itinerary',
            'image', 'image_url',
            'is_featured', 'is_active', 'order',
            'title_en', 'duration_en', 'departure_point_en',
            'short_description_en', 'description_en',
            'includes_en', 'not_includes_en', 'itinerary_en',
        ]
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 2}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'includes': forms.Textarea(attrs={'rows': 3}),
            'not_includes': forms.Textarea(attrs={'rows': 3}),
            'itinerary': forms.Textarea(attrs={'rows': 4}),
            'short_description_en': forms.Textarea(attrs={'rows': 2}),
            'description_en': forms.Textarea(attrs={'rows': 4}),
            'includes_en': forms.Textarea(attrs={'rows': 3}),
            'not_includes_en': forms.Textarea(attrs={'rows': 3}),
            'itinerary_en': forms.Textarea(attrs={'rows': 4}),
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
        fields = ['name', 'summary', 'order', 'is_active', 'name_en', 'summary_en']
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 2}),
            'summary_en': forms.Textarea(attrs={'rows': 2}),
        }


class PanelSiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = [
            'site_name', 'tagline', 'meta_description', 'phone',
            'whatsapp_number', 'email', 'instagram_url', 'address', 'years_experience',
            'logo_url', 'hero_image_url', 'about_image_url', 'about_bg_url',
        ]
        widgets = {'meta_description': forms.Textarea(attrs={'rows': 2})}
