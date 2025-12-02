from django.contrib import admin
from django.urls import path, include

from mixed_app.views import asosiy_sahifa

urlpatterns = [
    path('home/', asosiy_sahifa,name='home'),
    path('home/'cars,, car_list, name='cars'),
]
