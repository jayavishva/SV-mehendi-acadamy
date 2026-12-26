from django import forms
from .models import Payment

class PaymentSubmissionForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ("transaction_id", "proof")
        widgets = {"transaction_id": forms.TextInput(attrs={"placeholder": "UPI UTR / transaction reference"})}
        help_texts = {"proof": "Upload a clear JPG, PNG or WebP payment screenshot."}

    def clean_transaction_id(self):
        value = self.cleaned_data["transaction_id"].strip()
        if Payment.objects.filter(transaction_id=value).exists():
            raise forms.ValidationError("This transaction reference has already been submitted.")
        if len(value) < 6:
            raise forms.ValidationError("Enter the full UPI transaction reference.")
        return value

    def clean_proof(self):
        f = self.cleaned_data["proof"]
        if f.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Screenshot must be 5 MB or smaller.")
        from PIL import Image, UnidentifiedImageError
        try:
            image = Image.open(f)
            if image.format not in ("JPEG", "PNG", "WEBP"):
                raise forms.ValidationError("Only JPG, PNG or WebP images are accepted.")
            image.verify()
            f.seek(0)
        except (UnidentifiedImageError, OSError):
            raise forms.ValidationError("The uploaded file is not a valid image.")
        return f
