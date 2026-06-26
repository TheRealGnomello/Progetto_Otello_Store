from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from otello_store.models import Prodotto, Categoria
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .forms import ClienteSignUpForm


# Create your views here.

class ItemCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Prodotto
    template_name = 'Createprodotto.html'
    fields = '__all__'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_staff


class HomePageView(ListView):
    model = Prodotto
    template_name = 'home.html'
    context_object_name = 'prodotti'

    def get_queryset(self):
        queryset = Prodotto.objects.all()

        categoria_id = self.request.GET.get('categoria')
        if categoria_id:
            queryset = queryset.filter(categoria_id=categoria_id)

        query_ricerca = self.request.GET.get('q')
        if query_ricerca:
            queryset = queryset.filter(nome__icontains=query_ricerca)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorie'] = Categoria.objects.all()
        return context


class ItemDetailView(DetailView):
    model = Prodotto
    template_name = 'prodotto.html'
    context_object_name = 'prodotto'


class SignUpView(CreateView):
    form_class = ClienteSignUpForm
    success_url = reverse_lazy('login')
    template_name = 'SubscribePage.html'


class ItemUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Prodotto
    template_name = 'Updateprodotto.html'
    fields = '__all__'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_staff


class ItemDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Prodotto
    template_name = 'Deleteprodotto.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_staff
