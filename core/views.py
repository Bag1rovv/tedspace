from django.shortcuts import render
from core.models import *
from .forms import *



def home(request):
    partner = Partner.objects.all()
    blog = Blog.objects.all()
    context = {
        'partners': partner,
        'blogs': blog,
    } 
    return render(request, 'index.html', context)
