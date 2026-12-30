from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_staff, name='add_staff'),

    path('staff/', views.staff_list, name='staff_list'),

    path('edit/<int:id>/', views.edit_staff, name='edit_staff'),

    path('delete/<int:id>/', views.delete_staff, name='delete_staff'),

]