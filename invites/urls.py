from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_invite, name='create_invite'),
    # path('accept/<uuid:token>/', views.accept_invite, name='accept_invite'),
]
