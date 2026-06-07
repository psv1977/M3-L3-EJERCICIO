from django.shortcuts import render
from .forms import ContactoForm


def home(request):
    enviado = False

    if request.method == "POST":
        form = ContactoForm(request.POST)

        if form.is_valid():
            enviado = True
            form = ContactoForm()
    else:
        form = ContactoForm()

    context = {
        "titulo": "Nebula X1",
        "form": form,
        "enviado": enviado,
    }

    return render(request, "home.html", context)