# language: pt
Funcionalidade: Finalizar a compra
  Como cliente da loja
  Quero informar meus dados e confirmar o pedido
  Para receber os produtos que escolhi

  Contexto:
    Dado que entrei na loja
    E que coloquei "Sauce Labs Backpack" no carrinho
    E que comecei a finalizar a compra

  Cenário: Compra concluída com todos os dados
    Quando informo todos os dados de entrega
    E confirmo o pedido
    Então vejo a mensagem "Thank you for your order!"
    E o carrinho fica vazio

  Esquema do Cenário: Dado de entrega obrigatório
    Quando informo os dados de entrega sem "<campo>"
    Então vejo o erro "<mensagem>"

    Exemplos:
      | campo     | mensagem                       |
      | nome      | Error: First Name is required  |
      | sobrenome | Error: Last Name is required   |
      | cep       | Error: Postal Code is required |

  Cenário: Desistir da compra não esvazia o carrinho
    Quando cancelo a compra
    Então o carrinho continua com "Sauce Labs Backpack"
