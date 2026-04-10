from modules.browsers import make_chrome_browser
from modules.scraper import BancoCentralScraper
from django.core.cache import cache
from ..models import Cotacao


class CotacaoService:

    CACHE_KEY = "cotacoes_atuais"
    CACHE_TIMEOUT = 60 * 5  # 5 minutos

    @staticmethod
    def buscar_cotacoes():
        driver = make_chrome_browser("--headless")

        try:
            scraper = BancoCentralScraper(driver)

            scraper.entrar_no_site()

            usd = scraper.cotacao_dolar()
            eur = scraper.cotacao_euro()

            return {
                "usd": usd,
                "eur": eur
            }

        finally:
            driver.quit()


    @staticmethod
    def salvar_cotacoes(data: dict):
        for moeda, valor in data.items():
            Cotacao.objects.create(
                moeda=moeda.upper(),
                valor=valor
            )


    @classmethod
    def obter_ou_atualizar(cls):

        # 1 tenta cache
        cache_data = cache.get(cls.CACHE_KEY)

        if cache_data:
            return cache_data

        # 2 busca scraper
        data = cls.buscar_cotacoes()

        # 3 salva banco
        cls.salvar_cotacoes(data)

        # 4 salva cache
        cache.set(cls.CACHE_KEY, data, cls.CACHE_TIMEOUT)

        return data


    @staticmethod
    def salvar_cotacoes(data: dict):

        for moeda, valor in data.items():

            Cotacao.objects.create(
                moeda=moeda.upper(),
                valor=valor
            )


    @staticmethod
    def obter_ou_atualizar():

        ultima = Cotacao.objects.first()

        # se tiver dados retorna
        if ultima:
            return {
                "usd": Cotacao.objects.filter(moeda="USD").first().valor,
                "eur": Cotacao.objects.filter(moeda="EUR").first().valor,
            }

        # senão busca
        data = CotacaoService.buscar_cotacoes()

        CotacaoService.salvar_cotacoes(data)

        return data