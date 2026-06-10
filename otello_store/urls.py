from django.urls import path
from .views import HomePageView
from .views import ItemCreateView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('prova', ItemCreateView.as_view(), name='homeProva'),

]