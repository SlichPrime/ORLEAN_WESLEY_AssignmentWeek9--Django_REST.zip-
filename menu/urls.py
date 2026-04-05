from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.get_menu),
    path('menu/create/', views.create_menu),
    path('menu/update/<str:name>/', views.update_menu),
    path('menu/delete/<str:name>/', views.delete_menu),
]