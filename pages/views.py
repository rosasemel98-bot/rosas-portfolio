from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import ContactMessage


def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(**form.cleaned_data)
            messages.success(request, "Thanks! Your message has been sent.")
            return redirect("home")
        messages.error(request, "Please check the highlighted fields and try again.")
    else:
        form = ContactForm()

    return render(request, "home.html", {"form": form})
