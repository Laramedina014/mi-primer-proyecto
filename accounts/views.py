from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
# Agregamos UserEditForm a la lista:
from .forms import PerfilForm, RegistroUsuarioForm, UserEditForm
from .models import Perfil




def cerrar_sesion(request):
  logout(request)
  return redirect("inicio")  # Redirige a tu home/inicio




@login_required
def perfil(request):
  perfil_usuario, _ = Perfil.objects.get_or_create(user=request.user)
  return render(
      request, "accounts/perfil.html", {"perfil": perfil_usuario}
  )


@login_required
def editar_perfil(request):
    perfil_usuario, _ = Perfil.objects.get_or_create(user=request.user)
    if request.method == "POST":
        user_form = UserEditForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil_usuario)
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            return redirect("perfil")
    else:
        user_form = UserEditForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil_usuario)
    return render(
        request,
        "accounts/editar_perfil.html",
        {
            "user_form": user_form,
            "perfil_form": perfil_form,
            "perfil": perfil_usuario,
        },
    )
  

def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)

        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user=user)
            return redirect("login")
    else:
        form = RegistroUsuarioForm()

    return render(request, "accounts/registro.html", {"form": form})



