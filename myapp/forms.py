from django import forms
from .models import taskModelClass

class taskFormClass(forms.ModelForm):
    class Meta:
        model = taskModelClass
        fields = ['title', 'description','is_completed']
