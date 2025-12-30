from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('api/chart-data/', views.chart_data, name='chart_data'),
]