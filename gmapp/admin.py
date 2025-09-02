from django.contrib import admin
from .models import Contact, Employee, ali, gm

@admin.register(gm)
class gmAdmin(admin.ModelAdmin):
    list_display = ("name", "qualification", "salary", "address", "marital_status")


@admin.register(ali)
class aliAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "email")
    search_fields = ("name", "email")

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "position", "department", "hire_date", "created_at")
    list_filter = ("department", "position", "hire_date")
    search_fields = ("first_name", "last_name", "email", "position", "department")
    ordering = ("-created_at",)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject")
