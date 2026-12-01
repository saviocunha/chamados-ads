from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para salvar os dados dos chamados -- TEMPORÁRIO
"""
chamados = []
proximo_id = 1


"""
ROTAS da aplicação:
"""
@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """"Salva um chamado"""

    # Declara as variáveis  globais
    global chamados
    global proximo_id

    #Obtem o conteúdo enviao via POST --> Lembrar de importar o request
    chamado = request.get_json()

    # Adiciona o Id ao chamado
    chamado ["id"] = proximo_id

    # Adiciona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    # incrementa o proximo id
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    },200


@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado,200
    return {"message": "Chamado não encontrado."}, 404

"""
[
    {
        "descricao": "A Impressoa não está conectando",
        "id": 1,
        "prioridade": "media",
        "solicitante": "Ana",
        "titulo": "Impressoa sem conexão"
    },
    {
        "descricao": "O nobeook não conecta no wi-fi",
        "id": 2,
        "prioridade": "baixa",
        "solicitante": "Pedro",
        "titulo": "Nobebook sem conexão"
    }
]
"""