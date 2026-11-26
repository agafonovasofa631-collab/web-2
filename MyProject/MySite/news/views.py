from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    print(request)
    return HttpResponse('Hello world')
def test(request):
    return HttpResponse("Тестовая страница")
# Create your views here.