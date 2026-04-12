from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get('/api/hello')
def hello_word():
    """Endpoint para testar a API, retorna um Hello World."""
    return {'message': 'Hello World'}


@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None)):
    """Endpoint para obter informações sobre restaurantes."""
    url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
    response = requests.get(url)
    
    try:
        response.raise_for_status()
    except requests.RequestException as e:
        return {"message": f"Erro ao acessar a API externa: {e}"}

    data = response.json()
    
    if restaurante is None:
        return data
    
    dados_restaurante = []
    
    for item in data:
        if item['Company'] == restaurante:
            dados_restaurante.append({
                "item": item['Item'],
                "price": item['price'],
                "description": item['description']
            })
    if dados_restaurante:
        return {"restaurante": restaurante, "cardapio": dados_restaurante}
    else:
        return {"message": "Restaurante não encontrado"}
    
