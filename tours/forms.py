from django import forms
from .models import BookingInquiry


class BookingInquiryForm(forms.ModelForm):
    class Meta:
        model = BookingInquiry
        fields = ['full_name', 'email', 'phone', 'travel_date', 'adults', 'children', 'notes']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Tu nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'correo@ejemplo.cl'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+56 9 1234 5678'}),
            'travel_date': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'adults': forms.NumberInput(attrs={'class': 'form-input', 'min': 1, 'max': 30}),
            'children': forms.NumberInput(attrs={'class': 'form-input', 'min': 0, 'max': 30}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'Hotel, consultas o requerimientos especiales...'}),
        }
