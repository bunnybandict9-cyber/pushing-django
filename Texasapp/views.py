from django.shortcuts import render,redirect
from .models import Contact



# Create your views here.
def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def services(request):
    return render(request,"services.html")

def contact(request):
    if request.method=="POST":
        Full_Name=request.POST.get("Full_Name")
        email=request.POST.get("email")
        message=request.POST.get("message")



        Contact.objects.create(Full_Name=Full_Name, email=email, message=message)
        return redirect('contact')


    return render(request,"contact.html")

