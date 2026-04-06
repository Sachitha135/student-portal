from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('add/', views.add_student),
    path('view/', views.view_students),
    path('edit/<int:id>/', views.edit_student),
    path('delete/<int:id>/', views.delete_student),
]