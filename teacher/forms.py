from django import forms
from student.models import Doubt

class AnswerForm(forms.ModelForm):
    class Meta:
        model = Doubt
        fields = ['answer']
        widgets = {
            'answer': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Write your answer...',
            })
        }
