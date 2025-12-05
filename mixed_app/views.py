
from django.shortcuts import render
from django.utils.log import request_logger

from.models import Car
# Create your views here.
def asosiy_sahifa(request):
    context = {}
    return render(request,'asosiy.html,',context)
def car_list(requuest):
    cars = Car.objects.all()
context = {
        'cars':cars

    }
 return render(request,'cars.html,context')