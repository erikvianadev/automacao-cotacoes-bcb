from django.urls import path
from .views import CotacaoView, HistoricoView, MoedaView, UltimaCotacaoView

urlpatterns = [
    path("cotacoes/", CotacaoView.as_view()),
    path("historico/", HistoricoView.as_view()),
    path("ultima/", UltimaCotacaoView.as_view()),
    path("<str:moeda>/", MoedaView.as_view()),
]