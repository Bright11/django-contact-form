from django.urls import path
from .views import *

urlpatterns = [
    path('',contactform, name='index')
]
