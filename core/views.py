from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib import messages

from .models import Idoso, Anotacao
from .forms import AnotacaoForm, IdosoForm


# Dashboard - lista todos os idosos

class HomeView(TemplateView):
    template_name = 'home.html'

class DashboardView(ListView):
    model = Idoso
    template_name = 'lista_idoso.html'
    context_object_name = 'idosos'


# Detalhes do idoso + lista de anotações
class IdosoDetailView(DetailView):
    model = Idoso
    template_name = 'idoso_detail.html'
    context_object_name = 'idoso'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        idoso = self.get_object()
        context['anotacoes'] = Anotacao.objects.filter(idoso=idoso).order_by('-data_hora')
        context['form'] = AnotacaoForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = AnotacaoForm(request.POST)
        if form.is_valid():
            anotacao = form.save(commit=False)
            anotacao.idoso = self.object
            anotacao.save()
            messages.success(request, "Anotação registrada com sucesso!")
            return redirect('idoso_detail', pk=self.object.pk)
        messages.error(request, "Erro ao registrar anotação. Verifique os campos.")
        return self.render_to_response(self.get_context_data(form=form))


# Criar anotação em página separada
class NovaAnotacaoView(CreateView):
    model = Anotacao
    form_class = AnotacaoForm
    template_name = 'nova_anotacao.html'

    def form_valid(self, form):
        idoso_id = self.kwargs.get('pk')
        idoso = get_object_or_404(Idoso, pk=idoso_id)
        anotacao = form.save(commit=False)
        anotacao.idoso = idoso
        anotacao.save()
        messages.success(self.request, "Anotação criada com sucesso!")
        return redirect('idoso_detail', pk=idoso_id)


# Editar anotação
class EditarAnotacaoView(UpdateView):
    model = Anotacao
    form_class = AnotacaoForm
    template_name = 'editar_anotacao.html'

    def form_valid(self, form):
        messages.success(self.request, "Anotação atualizada com sucesso!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('idoso_detail', kwargs={'pk': self.object.idoso.id})


# Deletar anotação
class DeletarAnotacaoView(DeleteView):
    model = Anotacao
    template_name = 'deletar_anotacao.html'

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Anotação excluída com sucesso!")
        return super().delete(request, *args, **kwargs)

    def get_success_url(self):
        return reverse_lazy('idoso_detail', kwargs={'pk': self.object.idoso.id})



class CadastroIdosoView(CreateView):
    model = Idoso
    form_class = IdosoForm
    template_name = 'cadastro_idoso.html'
    success_url = '/lista_idoso/'