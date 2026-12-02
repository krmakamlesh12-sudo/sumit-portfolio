from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm

def home(request):
    form = ContactForm()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your message has been saved. I'll get back to you soon.")
            return redirect("home")
        messages.error(request, "Please check the form and correct the highlighted fields.")
    return render(request, "portfolio/home.html", {"form": form})
