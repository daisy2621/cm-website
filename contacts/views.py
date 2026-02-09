from django.shortcuts import render, redirect
from .models import Contact

def home(request):
    return render(request, 'contacts/home.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        return redirect('thank_you')
    return render(request, 'contacts/contact.html')

def thank_you(request):
    return render(request, 'contacts/thank_you.html')
