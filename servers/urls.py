from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('logs/', views.logs, name='logs'),
    path('create/<str:event_type>/', views.create_event, name='create_event'),
]