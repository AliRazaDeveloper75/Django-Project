from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import Employee, ali, gm


# Create your views here.
def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')
 
def service(request):
    return render(request, 'services.html')

def contact(request):
    return render(request, 'contactus.html')


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # Save data to database
            return render(request, "contact_success.html")  # Success page
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})




def add_ali(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")

        ali.objects.create(
            name=name,
            age=age,
            email=email
        )

        return redirect("ali_success")  # redirect after saving

    return render(request, "add_ali.html")  

def ali_success(request):
    return render(request, "ali_success.html")

def add_employee(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        position = request.POST.get("position")
        department = request.POST.get("department")
        hire_date = request.POST.get("hire_date")

        Employee.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            position=position,
            department=department,
            hire_date=hire_date,
        )

        return redirect("employee_success")  # redirect after saving

    return render(request, "add_employee.html")

def employee_success(request):
    return render(request, "employee_success.html")


def add_gm(request):
    if request.method == "POST":
        name = request.POST.get("name")
        qualification = request.POST.get("qualification")
        salary = request.POST.get("salary")
        address = request.POST.get("address")
        marital_status = request.POST.get("marital_status")

        gm.objects.create(
            name=name,
            qualification=qualification,
            salary=salary,
            address=address,
            marital_status=marital_status
        )

        return redirect("gm_success")  # redirect after saving

    return render(request, "add_gm.html")

def gm_success(request):
    return render(request, "gm_success.html")
 