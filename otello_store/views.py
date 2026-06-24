from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView
from otello_store.models import Prodotto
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
        query = self.request.GET.get('q')
        if query:
            return Prodotto.objects.filter(nome__icontains=query)
        return Prodotto.objects.all()


class ItemDetailView(DetailView):
    model = Prodotto
    template_name = 'prodotto.html'
    context_object_name = 'prodotto'
class SignUpView(CreateView):
    form_class = ClienteSignUpForm
    success_url = reverse_lazy('login')
    template_name = 'SubscribePage.html'