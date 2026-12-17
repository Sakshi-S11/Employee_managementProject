from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import(
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Employee
from .forms import EmployeeForm

#display all employees
class EmployeeListView(ListView):
    model=Employee
    template_name='employees/employee_list.html'
    context_object_name='employees'

#Add new Employee
class EmployeeCreateView(CreateView):
    model=Employee
    form_class=EmployeeForm
    template_name='employees/employee_form.html'
    success_url=reverse_lazy('employee_list')

#update employees
class EmployeeUpdateView(UpdateView):
    model=Employee
    form_class=EmployeeForm
    template_name='employees/employee_form.html'
    success_url=reverse_lazy('employee_list')

#Delete employees
class EmployeeDeleteView(DeleteView):
    model=Employee
    form_class=EmployeeForm
    template_name='employees/employee_form.html'
    success_url=reverse_lazy('employee_list')
    


# Create your views here.
