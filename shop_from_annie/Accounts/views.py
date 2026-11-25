from django.shortcuts import render
from .forms import RegistrationForm
from .models import Profile
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.views.generic import TemplateView
from django.contrib.auth import login

# Create your views here.

class Home(TemplateView):
    template_name = 'home.html'

class Registration(CreateView):
    model = Profile
    template_name = 'register.html'
    form_class = RegistrationForm
    success_url = reverse_lazy('home')

    
