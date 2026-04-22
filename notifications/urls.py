from django.urls import path
from .views import test_api

urlpatterns = [
    path('send/', test_api),
]