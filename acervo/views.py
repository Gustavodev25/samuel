from django.shortcuts import render, redirect
from django.views.generic import ListView
from django.contrib import messages
from django.utils import timezone
from .models import Livro, Revista, MidiaDigital, Emprestimo
from .forms import EmprestimoForm


def home(request):
    return render(request, "acervo/home.html")


class ItemListView(ListView):
    template_name = "acervo/item_list.html"
    context_object_name = "itens"

    def get_queryset(self):
        livros = list(Livro.objects.all())
        revistas = list(Revista.objects.all())
        midias = list(MidiaDigital.objects.all())
        return livros + revistas + midias


class EmprestimoListView(ListView):
    model = Emprestimo
    template_name = "acervo/emprestimo_list.html"
    context_object_name = "emprestimos"
    ordering = ["-criado_em"]


def emprestar(request):
    if request.method == "POST":
        form = EmprestimoForm(request.POST)
        if form.is_valid():
            try:
                emprestimo = form.save()
                messages.success(
                    request,
                    f"Empréstimo realizado com sucesso! Prazo: {emprestimo.prazo}",
                )
                return redirect("emprestimos")
            except Exception as e:
                messages.error(request, f"Erro ao realizar empréstimo: {str(e)}")
    else:
        form = EmprestimoForm()

    return render(request, "acervo/emprestar.html", {"form": form})
