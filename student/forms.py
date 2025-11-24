from django import forms
from .models import Doubt

class DoubtForm(forms.ModelForm):
    class Meta:
        model = Doubt
        fields = ['question', 'attachment']
        widgets = {
            'question': forms.Textarea(attrs={'placeholder': 'Type your doubt...', 'rows': 3}),
        }
