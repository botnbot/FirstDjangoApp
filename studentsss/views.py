from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

from studentsss.forms import StudentForm
from studentsss.models import Student, MyModel


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'studentsss/student_form.html'
    success_url = reverse_lazy('studentsss:student_list')


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'studentsss/student_form.html'
    success_url = reverse_lazy('studentsss:student_list')


class MyModelCreateView(CreateView):
    model = MyModel
    fields = ['name', 'description']
    template_name = 'studentsss/my_model_form.html'
    success_url = reverse_lazy('studentsss:my_model_list')


class MyModelListView(ListView):
    model = MyModel
    template_name = 'studentsss/my_model_list.html'
    context_object_name = 'mymodels'


class MyModelDetailView(DetailView):
    model = MyModel
    template_name = 'studentsss/my_model_detail.html'
    context_object_name = 'mymodel'


class MyModelUpdateView(UpdateView):
    model = MyModel
    fields = ['name', 'description']
    template_name = 'studentsss/my_model_form.html'
    success_url = reverse_lazy('studentsss:my_model_list')


class MyModelDeleteView(DeleteView):
    model = MyModel
    fields = ['name', 'description']
    template_name = 'studentsss/my_model_confirm_delete.html'
    success_url = reverse_lazy('studentsss:my_model_list')


def about(request):
    return render(request, 'studentsss/about.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        message = request.POST.get('message')
        return HttpResponse(f'Спасибо {name}! Ваше сообщение получено.')
    return render(request, 'studentsss/contact.html')


def example(request):
    return render(request, 'studentsss/example.html')


def index(request):
    student = get_object_or_404(Student, id=2)
    context = {
        'student_name': f'{student.first_name} {student.last_name}',
        'student_year': student.get_year_display(),
    }
    return render(request, 'studentsss/index.html', context=context)


def student_list(request):
    students = Student.objects.all()
    context = {'students': students}
    return render(request, 'studentsss/student_list.html', context)


def student_detail(request, student_id):
    student = Student.objects.get(id=student_id)
    context = {'student': student}
    return render(request, 'studentsss/student_detail.html', context)
