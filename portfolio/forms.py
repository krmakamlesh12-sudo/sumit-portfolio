from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Your name", "autocomplete": "name"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "you@example.com", "autocomplete": "email"
            }),
            "message": forms.Textarea(attrs={
                "placeholder": "Tell me a little about your project...", "rows": 5
            }),
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter at least 2 characters.")
        return name
