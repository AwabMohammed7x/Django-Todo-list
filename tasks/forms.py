

from dataclasses import fields
from xml.parsers.expat import model

from .models import Tasks ,User, Report
from django import forms
class TaskForm(forms.ModelForm):
    class Meta:
        model = Tasks
        fields = ['title', 'descriptions', 'status']
        widgets = {
            'descriptions': forms.Textarea(attrs={'class': 'form-control'})
            }
        
class Reportform(forms.ModelForm):
    class Meta:
        model= Report
        fields=['name', 'descriptions']
        widgets = {
            'descriptions': forms.Textarea(attrs={'class': 'form-control'})
            }