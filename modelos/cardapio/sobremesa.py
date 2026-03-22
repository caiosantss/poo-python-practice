from modelos.cardapio.item_cardapio import ItemCardapio

class Sobremesa(ItemCardapio):
    def __init__(self, nome, preco, descricao) -> None:
        super().__init__(nome, preco)
        self.descricao = descricao
    
    def aplicar_desconto(self):
        return super().aplicar_desconto()

    def __str__(self) -> str:
        return f"Sobremesa: {self._nome}"