from django.urls import path
from . import views

urlpatterns = [
    path('api/chart-data/', views.chart_data_api, name='chart_data_api'),
    # URL para el frontend (punto 3)
    path('', views.dashboard_view, name='dashboard'), 
]from django.urls import path
from . import views

urlpatterns = [
    path('api/chart-data/', views.chart_data_api, name='chart_data_api'),
    # URL para el frontend (punto 3)
    path('', views.dashboard_view, name='dashboard'), 
]