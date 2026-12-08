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
    """Salva um chamado"""

    # Declara as variáveis  globais
    global chamados
    global proximo_id

    #Obtem o conteúdo enviao via POST --> Lembrar de importar o request
    chamado = request.get_json()

    # Adiciona o Id ao chamado
    chamado ["id"] = proximo_id

    # Define o status inicial do chamado
    chamado["status"] = "aberto"

    # Adiciona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    # incrementa o proximo id
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    },201


@app.get("/chamados")
def read_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def read_chamado(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado,200
    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Edita um chamado"""
    # 1 - Localizar o chaado que o cliente/usuario quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - obter os dados do cliente
            dados = request.get_json()

            # 3 - atualizar as informações
            dados ["id"] = chamado_id
            chamados[indice] = dados

            # 4 - Retornar o resultado para o cliente
            return {
                "message": "chamado editado",
                "chamado": dados
            },200
    return {"message": "chamado não encontrado"}, 404



@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
        """Deleta um chamado"""
     # 1 - Localizar o chaado que o cliente/usuario quer excluir
        for indice, chamado in enumerate(chamados):
            if chamado["id"] == chamado_id:
                # 2 - Exluir o chamado da lista
                chamados.pop(indice)
                return{
                    "message": "Chamado removido com sucesso"
                }, 200
            
        return {"message": "chamado não encontrado"}, 404