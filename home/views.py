from urllib import request
from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages
# Create your views here.

def index(request):
    context = {
        "variable1": "Hello, World!",
        "variable2": "This is Django"
    }
    return render(request, "index.html", context)

def about(request):
    # return HttpResponse("This is the ABOUT page.")
    return render(request, "about.html")
def services(request):
    # return HttpResponse("This is the SERVICES page.")
    return render(request, "services.html")

def privacy_policy(request):
    return render(request, "privacy_policy.html")
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')

        if name and email and phone and desc:  # basic check
            contact = Contact(name=name, email=email, phone=phone, desc=desc, date=datetime.today())
            contact.save()
            messages.success(request, 'Your message has been sent successfully!')
        else:
            messages.error(request, 'Please fill the form correctly.')
    return render(request, "contact.html")
