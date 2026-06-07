from django import forms


class ContactoForm(forms.Form):
    nombre = forms.CharField(
        max_length=50,
        label="Nombre"
    )
    correo = forms.EmailField(
        label="Correo electrónico"
    )
    mensaje = forms.CharField(
        widget=forms.Textarea,
        label="Mensaje",
        max_length=500
    )