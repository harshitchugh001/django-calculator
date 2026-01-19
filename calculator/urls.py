from django.urls import path
from .api_views import CalculateAPI, HistoryAPI
from .views import calculator_view

urlpatterns = [
    path('', calculator_view, name='calculator'),
    path('calculate/', CalculateAPI.as_view(), name='api-calculate'),
    path('history/', HistoryAPI.as_view(), name='api-history'),
]
