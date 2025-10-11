from django import forms
from .models import *


class ContactForm(forms.ModelForm):
   class Meta:
      model = Contact
      fields = ('name','surname','email','position','country','message')
      widgets ={
         'name':forms.TextInput(attrs={'class': 'input_small'}),
         'surname': forms.TextInput(attrs={'class': 'input_small'}),
         'email': forms.EmailInput(attrs={'class': 'input_medium'}),
         'position':forms.TextInput(attrs={'class': 'input_medium'}),
         'company': forms.TextInput(attrs={'class': 'input_medium'}),
         'country': forms.TextInput(attrs={'class': 'input_medium'}),
         'message': forms.Textarea(attrs={'class': 'input_large'}),
      }