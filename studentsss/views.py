from django.http import HttpResponse
from django.shortcuts import render


def example_view(request):
    return render(request,'app/example.html')


def show_data(request):
    if request.method == 'GET':
        return render(request, 'show_data.html')


def submit_data(request):
    if request.method =='POST':
        return HttpResponse('Данные отправлены')