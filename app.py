from flask import Flask, request
from flasgger import Swagger

from pathlib import Path
from db import init_app, get_db


# criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)


# Criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

# Colocar o nome dess pasta + arquivo de bd no config["DATASET"]
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")

# Iniciar a aplicação registrando o banco de dados
init_app(app)

# cria a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info":{
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    },
    "tags": [
        {"name": "Sistema", "description": "Verificação de disponibilidade da API"},
        {"name": "Chamados", "description": "Operações de cadastro, consulta, atualização e exclusão"}
    ]
})

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
      return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return(f"O campo {campo} está vazio. Por favor, preencha")
    return None


"""
ROTAS da aplicação:
"""
@app.get("/")
def inicio():
    """Verifica se a API está no ar
    Retorna uma mensagem indicando que o servidor está em funcionamento.
    ---
    tags:
      - Sistema
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Cadastra Chamado
    Esta rota cadastra os chamados na API e define o status inicial como aberto.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado
        schema:
          type: object
          properties:
            message:
              type: string
              example: Chamado criado
            chamado:
              type: object
              properties:
                id: {type: integer, example: 1}
                titulo: {type: string, example: Impressora sem conexão}
                descricao: {type: string, example: A impressora não aparece na rede.}
                solicitante: {type: string, example: Ana}
                prioridade: {type: string, example: media}
                status: {type: string, example: aberto}
      400:
        description: Dados inválidos ou corpo que não é objeto JSON
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: O campo titulo está vazio. Por favor, preencha

    """
    #Obtem o conteúdo enviao via POST --> Lembrar de importar o request
    dados = request.get_json()

    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return{"mensagem": erro}, 400

    #salvar no banco de dados
    db = get_db()

    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
            "VALUES (?, ?, ?, ?)",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
        )
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()   

    return {
        "message": "Chamado criado",
        "chamado": dict(chamado)
    },201


@app.get("/chamados")
def read_chamados():
    """Lista todos os chamados
    Retorna um array JSON com os chamados cadastrados; sem registros, retorna [].
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    db = get_db()

    registros = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status"
            " FROM chamados ORDER BY id"
    ).fetchall()

    return[dict(registro) for registro in registros], 200
      


@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Consulta um chamado pelo id
    Retorna o chamado correspondente ou 404 se o id não existir.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        required: true
        type: integer
        example: 1
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id: {type: integer, example: 1}
            titulo: {type: string, example: Impressora sem conexão}
            descricao: {type: string, example: A impressora do laboratório não aparece na rede.}
            solicitante: {type: string, example: Ana}
            prioridade: {type: string, example: media}
            status: {type: string, example: aberto}
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    db = get_db()

    chamado = db.execute(
         "SELECT id, titulo, descricao, solicitante, prioridade, status"
        " FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualiza um chamado
    Atualiza os campos editáveis, preserva o id e devolve o chamado atualizado.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        required: true
        type: integer
        example: 1
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão (atualizado)
            descricao:
              type: string
              example: Teste após reinstalação do driver.
            solicitante:
              type: string
              example: Ana Paula
            status:
              type: string
              example: em-andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado
        schema:
          type: object
          properties:
            message: {type: string, example: chamado editado}
            chamado:
              type: object
              properties:
                id: {type: integer, example: 1}
                titulo: {type: string, example: Impressora sem conexão (atualizado)}
                descricao: {type: string, example: Teste após reinstalação do driver.}
                solicitante: {type: string, example: Ana Paula}
                prioridade: {type: string, example: alta}
                status: {type: string, example: em-andamento}
      400:
        description: Dados inválidos
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: O campo status está vazio. Por favor, preencha
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    
    db = get_db()

    # 1 - Verifica se o chamado existe
    existente = db.execute(
        "SELECT id FROM chamados WHERE id = ?", (chamado_id,)
    ).fetchone()

    if existente is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    # 2 - Validar os dados recebidos
    dados = request.get_json()
    
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade", "status"])

    if erro:
        return{"mensagem": erro}, 400

    # 3 - Atualizar os dados
    with db:
        db.execute(
            "UPDATE chamados"
            " SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?"
            " WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            )
        )
    # 4 - Devolver o registro atualizado
    chamado = db.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status"
        " FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    return {
        "message": "chamado editado",
        "chamado": dict(chamado)
    }, 200



@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Remove um chamado
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        required: true
        type: integer
        example: 1
    responses:
      204:
        description: Chamado removido (sem corpo)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    db = get_db()

    # 1 - Verifica se o chamado existe
    existente = db.execute(
        "SELECT id FROM chamados WHERE id = ?", (chamado_id,)
    ).fetchone()

    if existente is None:
        return{"mensagem": "Chamado não encontrado"}, 404

    with db:
        db.execute("DELETE from chamados WHERE id = ?", (chamado_id,))

    return "", 204
    