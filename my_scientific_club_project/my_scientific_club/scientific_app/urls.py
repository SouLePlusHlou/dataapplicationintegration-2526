from django.urls import path
from . import views

urlpatterns = [
    path('', views.roi_calculator, name='roi_calculator'),
]