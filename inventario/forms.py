from django import forms
from .models import Videojuego
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class VideojuegoForm(forms.ModelForm):

    class Meta:
        model = Videojuego
        fields = '__all__'

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo'].strip()

        if len(titulo) < 3:
            raise forms.ValidationError(
                'El título debe tener al menos 3 caracteres.'
            )

        return titulo

    def clean_precio(self):
        precio = self.cleaned_data['precio']

        if precio <= 0:
            raise forms.ValidationError(
                'El precio debe ser mayor a cero.'
            )

        return precio

    def clean_stock(self):
        stock = self.cleaned_data['stock']

        if stock > 999:
            raise forms.ValidationError(
            'El stock no puede superar las 999 unidades.'
            )

        return stock

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class CompraForm(forms.Form):
    cantidad = forms.IntegerField(
        min_value=1,
        label='Cantidad',
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'min': '1'
        })
    )
