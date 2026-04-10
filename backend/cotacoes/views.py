from django.core.cache import cache
from rest_framework.views import APIView
from rest_framework.response import Response

from .services.scraper_service import CotacaoService


class CotacaoView(APIView):

    def get(self, request):

        data = CotacaoService.obter_ou_atualizar()

        return Response(data)
    
from rest_framework.generics import ListAPIView
from .models import Cotacao
from .serializer import CotacaoSerializer


class HistoricoView(ListAPIView):

    serializer_class = CotacaoSerializer

    def get_queryset(self):
        moeda = self.request.query_params.get("moeda")

        queryset = Cotacao.objects.all()

        if moeda:
            queryset = queryset.filter(moeda=moeda.upper())

        return queryset

class UltimaCotacaoView(APIView):

    def get(self, request):

        data = {}

        moedas = (
            Cotacao.objects
            .values_list("moeda", flat=True)
            .distinct()
        )

        for moeda in moedas:

            ultima = (
                Cotacao.objects
                .filter(moeda=moeda)
                .first()
            )

            data[moeda.lower()] = ultima.valor

        return Response(data)

class MoedaView(APIView):

    def get(self, request, moeda):

        cotacao = (
            Cotacao.objects
            .filter(moeda=moeda.upper())
            .first()
        )

        if not cotacao:
            return Response({"error": "moeda não encontrada"}, status=404)

        return Response({
            "moeda": moeda.upper(),
            "valor": cotacao.valor,
            "data": cotacao.criado_em
        })