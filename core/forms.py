from django import forms
from .models import *


class ContactForm(forms.ModelForm):
   class Meta:
      model = Contact
      fields = ('name','surname','email','position','country','message')
      widgets ={
         'name':forms.TextInput(attrs={'class': 'input_small','placeholder': 'Name'}),
         'surname': forms.TextInput(attrs={'class': 'input_small','placeholder': 'Surname'}),
         'email': forms.EmailInput(attrs={'class': 'input_medium','placeholder': 'Email'}),
         'position':forms.TextInput(attrs={'class': 'input_medium','placeholder': 'Position'}),
         'company': forms.TextInput(attrs={'class': 'input_medium','placeholder': 'Company'}),
         'country': forms.TextInput(attrs={'class': 'input_medium','placeholder': 'Contry'}),
         'message': forms.TextInput(attrs={'class': 'input_large','placeholder': 'Message'}),
      }