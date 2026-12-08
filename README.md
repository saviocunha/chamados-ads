# Chamados ADS


## Objetivo 
Criar a estrutura de uma API de chamados de suporte com Flask. Atividade desenvolvida na disciplina de **Programação para a Web** (curso de Análise e Desenvolvimento de Sistemas — UFCA), sob orientação do Prof. Dr. Jayr Alencar Pereira.

## Aluno

- **Nome:** Francisco Sávio Sousa da Cunha
- **E-mail:** savio.cunha@aluno.ufca.edu.br
- **Curso:** ADS - UFCA
- **Repositório:** https://github.com/saviocunha/chamados-ads

## Tecnologias

- Python 3.14
- Flask
- Flasgger (documentação Swagger)
- uv (para instalar as dependências e rodar o projeto)

## Como rodar

Primeiro clone o repositório e entre na pasta:

```bash
git clone https://github.com/saviocunha/chamados-ads.git
cd chamados-ads
```

É recomendado usar um ambiente virtual para não misturar as dependências do projeto
com as do sistema. 

```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows
```

Instale o uv.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Instale as dependências:

```bash
uv sync --locked
```

As dependências (`flask` e `flasgger`) estão declaradas no `pyproject.toml`.
Se precisar adicionar o Flasgger manualmente em outro ambiente, use `uv add flasgger`.

Rode a aplicação

Localmente:

```bash
uv run flask --app app run
```

No Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Aí é só abrir **http://127.0.0.1:5000** no navegador.

Para encerrar a aplicação pressione CTRL + C.

Para sair do ambiente virtual depois, é só rodar `deactivate`.

## Rotas

| Método | Rota | Descrição | Status de sucesso | Erro |
| --- | --- | --- | --- | --- |
| GET | `/` | Verifica se a API está no ar | 200 | — |
| POST | `/chamados` | Cadastra um novo chamado | 201 | — |
| GET | `/chamados` | Lista todos os chamados | 200 | — |
| GET | `/chamados/{id}` | Consulta um chamado pelo `id` | 200 | 404 |
| PUT | `/chamados/{id}` | Atualiza os campos editáveis, preservando o `id` | 200 | 404 |
| DELETE | `/chamados/{id}` | Remove um chamado | 204 (sem corpo) | 404 |

O `{id}` é sempre um número inteiro. Todas as respostas são em JSON
(`Content-Type: application/json`), exceto o `204` do `DELETE`, que não possui corpo.
Por enquanto os dados ficam em memória e são perdidos ao reiniciar o servidor.

## Documentação (Swagger)

A documentação é gerada com **Flasgger** (Swagger 2.0) e fica disponível com a aplicação rodando:

- **Swagger UI:** <http://127.0.0.1:5000/apidocs/>
- **Especificação JSON:** <http://127.0.0.1:5000/apispec_1.json>

Na Swagger UI, use o botão **Try it out** de cada operação para executar as requisições.
As operações estão agrupadas nas tags `Sistema` e `Chamados`.

> Use a URL com a barra final (`/apidocs/`). Sem a barra, o Flask responde com um
> redirecionamento `308` para a versão com barra.

## Testando com o Postman

Com a aplicação rodando (`uv run flask --app app run`), abra o Postman e crie uma
coleção chamada **Chamados ADS**. A mesma sequência pode ser executada pela Swagger
UI em <http://127.0.0.1:5000/apidocs/> usando **Try it out**.

Para não repetir a URL em cada requisição, crie uma variável na coleção:
aba **Variables** → `base_url` = `http://localhost:5000 ou a url criada pelo github`.
Nas requisições abaixo use `{{base_url}}` no lugar do endereço.

### 1. Verificar se a API está no ar — `GET /`

| Campo | Valor |
| --- | --- |
| Método | `GET` |
| URL | `{{base_url}}/` |
| Body | nenhum |

Clique em **Send**. Esperado: status **200** e corpo

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### 2. Cadastrar um chamado — `POST /chamados`

| Campo | Valor |
| --- | --- |
| Método | `POST` |
| URL | `{{base_url}}/chamados` |
| Body | `raw` → tipo **JSON** |

Cole no corpo:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

> Ao escolher **Body → raw → JSON**, o Postman já envia o cabeçalho
> `Content-Type: application/json`. Se esse cabeçalho faltar, a API responde
> **415 Unsupported Media Type**.

Clique em **Send**. Esperado: status **201** e corpo

```json
{
  "message": "Chamado criado",
  "chamado": {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "id": 1,
    "status": "aberto"
  }
}
```

O `id` é gerado pela API e o `status` inicial é sempre `"aberto"`.
Envie o mesmo `POST` mais uma vez: o novo chamado recebe `id: 2` e o anterior
continua armazenado.

### 3. Listar os chamados — `GET /chamados`

| Campo | Valor |
| --- | --- |
| Método | `GET` |
| URL | `{{base_url}}/chamados` |
| Body | nenhum |

Esperado: status **200** e um array com todos os chamados cadastrados.
Se nenhum chamado tiver sido criado, o retorno é `[]`.

### 4. Consultar um chamado pelo id — `GET /chamados/1`

| Campo | Valor |
| --- | --- |
| Método | `GET` |
| URL | `{{base_url}}/chamados/1` |
| Body | nenhum |

Esperado: status **200** e os dados do chamado de `id` 1.

### 5. Atualizar um chamado — `PUT /chamados/1`

| Campo | Valor |
| --- | --- |
| Método | `PUT` |
| URL | `{{base_url}}/chamados/1` |
| Body | `raw` → tipo **JSON** |

Envie todos os campos editáveis (o `id` é preservado pela API):

```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Teste após reinstalação do driver.",
  "solicitante": "Ana Paula",
  "status": "em-andamento",
  "prioridade": "alta"
}
```

Esperado: status **200** e corpo com `"message": "chamado editado"` e o chamado
atualizado, mantendo o mesmo `id`. Para um `id` inexistente, o retorno é **404**.

### 6. Excluir um chamado — `DELETE /chamados/1`

| Campo | Valor |
| --- | --- |
| Método | `DELETE` |
| URL | `{{base_url}}/chamados/1` |
| Body | nenhum |

Esperado: status **200**, sem corpo. Para um `id` inexistente, o retorno é **404**.

### 7. Testar um id inexistente — `GET /chamados/99`

Repita a requisição de consulta trocando `1` por `99`.

Esperado: status **404** e corpo

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Registro de testes

O resultado da execução dos cenários de teste está em [`TESTES.md`](TESTES.md).
O roteiro completo da atividade está em
[`documentos/roteiro-semana-03.html`](documentos/roteiro-semana-03.html).

## Licença

MIT.
