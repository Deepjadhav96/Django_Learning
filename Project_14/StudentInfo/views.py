from django.shortcuts import render
from .models import StudentInfo

def Student_Info(request):
    students  = StudentInfo.objects.all()
    return render(request,'portfolio/studentInfo.html',{'students':students})