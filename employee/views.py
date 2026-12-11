from django.shortcuts import render, redirect
from .models import Employee
from .forms import EmployeeForm
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.db.models import Sum, Avg
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm



@login_required
def add_employee(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = EmployeeForm()

    return render(request, 'employees/add_employee.html', {
        'form': form
    })

@login_required
def employee_list(request):
    query = request.GET.get('search', '')

    employees = Employee.objects.all().order_by('id')

    if query:
        employees = employees.filter(
            Q(name__icontains=query) |
            Q(employee_id__icontains=query)
        )

    return render(request, 'employees/employee_list.html', {
        'employees': employees,
        'query': query
    })

@login_required
def edit_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/edit_employee.html', {
        'form': form,
        'employee': employee
    })

@login_required
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return redirect('employee_list')


@login_required
def dashboard(request):

    total = Employee.objects.count()

    total_salary = Employee.objects.aggregate(
        total=Sum('salary')
    )['total'] or 0

    average_salary = Employee.objects.aggregate(
        average=Avg('salary')
    )['average'] or 0

    context = {
        'total': total,
        'total_salary': total_salary,
        'average_salary': average_salary,
    }

    return render(
        request,
        'employees/dashboard.html',
        context
    )

def user_login(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'employees/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def settings_page(request):
    return render(request, 'employees/settings.html')

@login_required
def change_password(request):

    if request.method == 'POST':
        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect('settings')

    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'employees/change_password.html', {
        'form': form
    })