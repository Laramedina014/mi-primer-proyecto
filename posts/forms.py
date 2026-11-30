from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        # Quitamos "autor" de los campos editables
        fields = ["titulo", "contenido", "estado", "imagen"]
        labels = {
            "titulo": "Título",
            "contenido": "Contenido",
            "estado": "Estado",
            "imagen": "Imagen destacada",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Escribe el título del post"
            }),
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Escribe el contenido del post",
                "rows": 6
            }),
            "estado": forms.Select(attrs={
                "class": "form-select"
            }),
            "imagen": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data.get("titulo", "")
        if len(titulo) < 5:
            raise forms.ValidationError(
                "El título debe tener al menos 5 caracteres."
            )
        return titulo

