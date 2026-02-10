from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
# Create your views here.
def welcome(request):
    return HttpResponse('welcome to First Lessonn in Views')

def total(request):
    return HttpResponse('1000')

def tax(request,number):
    return HttpResponse(number*0.15)

def landpage(request):
    return HttpResponse('welcome to home page')

def my_fun(request,name):
    return HttpResponse(name)

def show_index(request):
    template=loader.get_template('index.html')
    return HttpResponse(template.render())

def depts(request):
    template=loader.get_template('depts.html')
    return HttpResponse(template.render())

def depts(request):

    departments=[
        "الموارد البشرية",
        "المحاسبة",
        "تقنية المعلومات",
        "قسم المشتريات",
    ]
    search=request.GET.get('search')

    if search:
        departments=[ d for d in departments if search in d]

    s="raghad asiri"
    tax="2500"
    template=loader.get_template('depts.html')

    context={
        'depts':departments,
        's1':s,
        't':tax
    }

    return HttpResponse(template.render(context,request))


