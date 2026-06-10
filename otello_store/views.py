from django.http import HttpResponse
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView

from otello_store.models import Categoria
from otello_store.models import Prodotto


# Create your views here.

class ItemCreateView(CreateView):
    model = Prodotto
    template_name = 'Createprodotto.html'
    fields = '__all__'


class HomePageView(TemplateView):
    template_name = 'home.html'

