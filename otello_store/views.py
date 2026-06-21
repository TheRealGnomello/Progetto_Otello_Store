from django.http import HttpResponse
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView

from otello_store.models import Categoria
from otello_store.models import Prodotto
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


# Create your views here.

class ItemCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Prodotto
    template_name = 'Createprodotto.html'
    fields = '__all__'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.request.user.is_staff


class HomePageView(TemplateView):
    template_name = 'home.html'
