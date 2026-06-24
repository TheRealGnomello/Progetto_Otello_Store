from django.urls import path
from .views import HomePageView, ItemDetailView
from .views import ItemCreateView
from .views import SignUpView
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('aggiungi-prodotto/', ItemCreateView.as_view(), name='crea_prodotto'),
    path('dettagli-prodotto/<int:pk>/', ItemDetailView.as_view(), name='dettagli_prodotto'),
    path('login/', LoginView.as_view(template_name='LoginPage.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('registrazione/', SignUpView.as_view(), name='registrazione'),
]
