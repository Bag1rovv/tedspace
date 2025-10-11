from django.shortcuts import render
from core.models import *
from .forms import *



def home(request):
    form = ContactForm()
    partner = Partner.objects.all()
    blog = Blog.objects.all()
    context = {
        'partners': partner,
        'blogs': blog,
        'form' :form,
    } 
    return render(request, 'index.html', context)
