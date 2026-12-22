class DashboardService:
    def __init__(self, product_repository, sale_repository):
        self.product_repository = product_repository
        self.sale_repository = sale_repository

    def obter_metricas(self):
        produtos = self.product_repository.listar()
        vendas = self.sale_repository.listar_vendas()
        receita = self.sale_repository.calcular_receita_total()

        return {
            'produtos': len(produtos),
            'vendas': len(vendas),
            'receita': receita
        }