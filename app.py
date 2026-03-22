from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida

restaurante_praca = Restaurante('praça', 'Gourmet')
bebida_suco = Bebida("Melancia", 5.0, "Grande")
prato_bife = Prato("Bife", 20.0, "Filé mignon")

def main():
    
    prato_bife.aplicar_desconto()
    bebida_suco.aplicar_desconto()
    restaurante_praca.adicionar_item_cardapio(bebida_suco)
    restaurante_praca.adicionar_item_cardapio(prato_bife)
    restaurante_praca.listar_cardapio


if __name__ == '__main__':
    main()