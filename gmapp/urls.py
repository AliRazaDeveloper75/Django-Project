from django.urls import path
from . import views

urlpatterns = [
    path('gm/add/', views.add_gm, name="add_gm"),
    path('gm/success/', views.gm_success, name="gm_success"),
    
    path('contact/', views.contact_view, name="contact"),
    path('ali/add/', views.add_ali, name="add_ali"),
    path('ali/success/', views.ali_success, name="ali_success"),
    path('employee/add/', views.add_employee, name="add_employee"),
    path('employee/success/', views.employee_success, name="employee_success"),
]

 