from django import forms #Importamos UserCreationForm
from django.contrib.auth.forms import UserCreationForm #Importamos el modelo de usuario por defecto
from django.contrib.auth.models import User #Creamos nuestro formulario heredando de UserCreationForm
from .models import Perfil


class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ["biografia", "link_web", "avatar", ]

class UserEditForm(forms.ModelForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
