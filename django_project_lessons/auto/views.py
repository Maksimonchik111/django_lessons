from django.shortcuts import render
from . import models
from django.views import generic


class CarListView(generic.ListView):
    template_name = 'cars.html'
    model = models.Car
    context_object_name = 'cars'

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')