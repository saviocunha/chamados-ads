# Registro de Testes — Semana 03

## Identificação

- **Aluno:** Francisco Sávio Sousa da Cunha
- **Disciplina:** ADS0021 — Programação para a Web (UFCA)
- **Data da execução:** 07/12/2026
- **Ambiente:** Python 3.14.10 · Flask 3.1.3 · Flasgger 0.9.7.1
- **Aplicação:** API de Chamados (dados em memória)
- **Servidor:** recém-iniciado antes do passo 1, sem reinício durante a sequência
- **Base URL:** `http://127.0.0.1:5000`
- **Documentação:** `http://127.0.0.1:5000/apidocs/`
- **IDs observados nesta execução:** `id1 = 1` · `id2 = 2`
- **Forma de execução:** requisições HTTP equivalentes ao **Try it out** da Swagger UI


## Resumo

| Passo | Operação | Resultado esperado | Status e resultado observados | Resultado |
| --- | --- | --- | --- | --- |
| 1 | `GET /chamados` | 200 e array vazio | 200 e `[]` | ✅ Sucesso |
| 2 | `POST /chamados` (dois chamados) | 201 nos dois, IDs distintos, `status: aberto` | 201 e 201; IDs 1 e 2; `status: aberto` | ✅ Sucesso |
| 3 | `GET /chamados` | 200 com os dois registros | 200 com 2 registros | ✅ Sucesso |
| 4 | `GET /chamados/{id}` (dois IDs) | 200 com os dados correspondentes | 200 e 200 | ✅ Sucesso |
| 5 | `PUT /chamados/1` | 200, mesmo ID, campos atualizados | 200, ID 1 preservado, campos atualizados | ✅ Sucesso |
| 6 | `GET /chamados/{id}` (dois IDs) | Primeiro atualizado, segundo intacto | Primeiro atualizado; segundo intacto | ✅ Sucesso |
| 7 | `DELETE /chamados/1` | 204, sem corpo | 204, corpo vazio | ✅ Sucesso |
| 8 | `GET /chamados/1` | 404 com mensagem JSON | 404 e `{"mensagem": "Chamado não encontrado"}` | ✅ Sucesso |
| 9 | `GET /chamados` | Apenas o segundo chamado | 200 com apenas o ID 2 | ✅ Sucesso |
| 10 | `PUT` e `DELETE /chamados/9999` | 404 nos dois, sem alterar registros | 404 e 404; lista final inalterada | ✅ Sucesso |

---

## Cenário 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 e array vazio.
- **Status e resultado observados:** HTTP **200**, corpo `[]`.
- **Indicação:** ✅ **Sucesso**

---

## Cenário 2 — Cadastrar dois chamados diferentes

- **Operação executada:** `POST /chamados` (duas vezes)
- **Resultado esperado:** HTTP 201 nos dois, IDs distintos e `status` inicial `aberto`.

**JSON enviado — chamado A:**

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

**JSON enviado — chamado B:**

```json
{
  "titulo": "Notebook não liga",
  "descricao": "O notebook da recepção não liga.",
  "solicitante": "Bruno",
  "prioridade": "alta"
}
```

- **Status e resultado observados:**
  - A: HTTP **201**, `id: 1`, `status: "aberto"`.
  - B: HTTP **201**, `id: 2`, `status: "aberto"`.
  - IDs distintos (`1` e `2`).
- **Indicação:** ✅ **Sucesso**

---

## Cenário 3 — Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 com os dois registros cadastrados.
- **Status e resultado observados:** HTTP **200**, array com 2 objetos (IDs 1 e 2).
- **Indicação:** ✅ **Sucesso**

---

## Cenário 4 — Consultar cada chamado pelo ID

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP 200 e os dados correspondentes.
- **Status e resultado observados:**
  - `GET /chamados/1` → **200** com o chamado "Impressora sem conexão".
  - `GET /chamados/2` → **200** com o chamado "Notebook não liga".
- **Indicação:** ✅ **Sucesso**

---

## Cenário 5 — Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/1`
- **Resultado esperado:** HTTP 200, mesmo ID e campos atualizados.

**JSON enviado:**

```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Teste após reinstalação do driver.",
  "solicitante": "Ana Paula",
  "status": "em-andamento",
  "prioridade": "alta"
}
```

- **Status e resultado observados:** HTTP **200**; `id` permaneceu **1**; todos os campos foram atualizados.
- **Indicação:** ✅ **Sucesso**

---

## Cenário 6 — Consultar os dois chamados novamente

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** primeiro atualizado e segundo preservado.
- **Status e resultado observados:**
  - `GET /chamados/1` → **200** com os dados atualizados no passo 5.
  - `GET /chamados/2` → **200** com os dados originais, sem alteração.
- **Indicação:** ✅ **Sucesso**

---

## Cenário 7 — Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP 202 Chamado excluído.
- **Status e resultado observados:** HTTP **200**, Chamado excluído).
- **Indicação:** ✅ **Sucesso**

---

## Cenário 8 — Consultar o chamado excluído

- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP 404 e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP **404**, corpo:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

- **Indicação:** ✅ **Sucesso**

---

## Cenário 9 — Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP 200 com apenas o segundo chamado.
- **Status e resultado observados:** HTTP **200**, array com 1 objeto (ID 2, "Notebook não liga").
- **Indicação:** ✅ **Sucesso**

---

## Cenário 10 — Atualizar e excluir um ID inexistente

- **Operação executada:** `PUT /chamados/9999` e `DELETE /chamados/9999`
- **Resultado esperado:** HTTP 404 nas duas operações, sem alterar os registros existentes.

**JSON enviado no PUT (corpo válido, ID inexistente):**

```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Teste após reinstalação do driver.",
  "solicitante": "Ana Paula",
  "status": "em-andamento",
  "prioridade": "alta"
}
```

- **Status e resultado observados:**
  - `PUT /chamados/9999` → HTTP **404**, `{"message": "chamado não encontrado"}`.
  - `DELETE /chamados/9999` → HTTP **404**, `{"message": "chamado não encontrado"}`.
  - `GET /chamados` após o passo 10 → **200** com o ID 2 inalterado.
- **Indicação:** ✅ **Sucesso**

---

## Conclusão

Os 10 cenários previstos foram executados com sucesso após as correções. O CRUD completo responde conforme o contrato (201, 200, 200, 200, 204 e 404 quando aplicável), e a documentação está disponível em `/apidocs/` com a especificação JSON em `/apispec_1.json`.

### Como reproduzir

```bash
uv sync --locked
uv run flask --app app run
```

1. Abrir `http://127.0.0.1:5000/apidocs/`.
2. Reiniciar o servidor antes do passo 1 e não reiniciá-lo até o passo 10.
3. Executar os passos na ordem da tabela, usando os IDs retornados pelos `POST`.



# Registro de Testes — CRUD com SQLite

---

## Cenário 1 — Linha de base

- **Operação executada:** `GET /chamados`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200 e a lista atual do banco (pode ser `[]`).
- **Status e resultado observados:** HTTP **200**, corpo `[]`.
- **Indicação:** ✅ Sucesso

## Cenário 2 — Cadastrar o chamado A

- **Operação executada:** `POST /chamados`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 201, ID gerado pela API, `status: "aberto"`.
- **Requisição enviada:**
```json
{
  "descricao": "A impressora não aparece na rede.",
  "prioridade": "media",
  "solicitante": "Ana",
  "titulo": "Impressora sem conexão"
}
```
- **Status e resultado observados:** HTTP **201**; `idA = 1`; `status: "aberto"`.
- **Evidência (resposta):** 
```json
  - {
      "chamado": {
      "descricao": "A impressora não aparece na rede.",
      "id": 1,
      "prioridade": "media",
      "solicitante": "Ana",
      "status": "aberto",
      "titulo": "Impressora sem conexão"
      },
      "message": "Chamado criado"
  }
```
- **Indicação:** ✅ Sucesso

## Cenário 3 — Consultar A antes do reinício

- **Operação executada:** `GET /chamados/{idA}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200 com os dados de A.
- **Status e resultado observados:** HTTP **200**; dados conferem.
- **Indicação:** ✅ Sucesso

## Cenário 4 — Persistência da criação (após reinício 1)

- **Operação executada:** reiniciar a API; depois `GET /chamados/{1}`
- **Reinício antes deste passo:** **sim (reinício 1)**
- **Resultado esperado:** HTTP 200 com os mesmos dados de A, provando persistência no SQLite.
- **Status e resultado observados:** HTTP **200**; registro de A permaneceu após o reinício.
- **Indicação:** ✅ Sucesso

## Cenário 5 — Cadastrar o chamado B (controle)

- **Operação executada:** `POST /chamados`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 201, ID diferente de `idA`, `status: "aberto"`.
- **Requisição enviada:**
```json
{
  "descricao": "Teclado do computador não funciona.",
  "prioridade": "alta",
  "solicitante": "João",
  "titulo": "Teclado com problema"
}
```
- **Status e resultado observados:** HTTP **201**; `idB = 2`; `idB != idA`.
- **Indicação:** ✅ Sucesso

## Cenário 6 — Atualizar A

- **Operação executada:** `PUT /chamados/{idA}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200, mesmo `idA`, campos atualizados.
- **Requisição enviada:**
```json
{
  "titulo": "Impressora sem conexão (atualizado)",
  "descricao": "Impressora não aparece na rede para impressão.",
  "solicitante": "Ana Maria",
  "prioridade": "alta",
  "status": "em-andamento"
}
```
- **Status e resultado observados:** HTTP **200**; `id` permaneceu `idA`; campos atualizados.
- **Indicação:** ✅ Sucesso

## Cenário 7 — Atualizar A não alterou B

- **Operação executada:** `GET /chamados/{idB}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200 com os dados originais de !.
- **Status e resultado observados:** HTTP **200**; B intacto.
- **Indicação:** ✅ Sucesso

## Cenário 8 — Persistência da atualização (após reinício 2)

- **Operação executada:** reiniciar a API; depois `GET /chamados/{idA}`
- **Reinício antes deste passo:** **sim (reinício 2)**
- **Resultado esperado:** HTTP 200 com os dados atualizados de A.
- **Status e resultado observados:** HTTP **200**; alterações persistiram.
- **Indicação:** ✅ Sucesso

## Cenário 9 — B continua intacto após reinício 2

- **Operação executada:** `GET /chamados/{idB}`
- **Reinício antes deste passo:** sim (reinício 2, já realizado)
- **Resultado esperado:** HTTP 200 com os dados originais de B.
- **Status e resultado observados:** HTTP **200**; B intacto.
- **Indicação:** ✅ Sucesso

## Cenário 10 — Excluir A

- **Operação executada:** `DELETE /chamados/{idA}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 204, sem corpo.
- **Status e resultado observados:** HTTP **204**, sem corpo.
- **Indicação:** ✅ Sucesso

## Cenário 11 — A não existe mais

- **Operação executada:** `GET /chamados/{idA}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 404 com mensagem JSON.
- **Status e resultado observados:** HTTP **404**, corpo:
```json
{
  "mensagem": "Chamado não encontrado"
}
```
- **Indicação:** ✅ Sucesso

## Cenário 12 — Excluir A não alterou B

- **Operação executada:** `GET /chamados/{idB}`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200 com B intacto.
- **Status e resultado observados:** HTTP **200**; B intacto.
- **Indicação:** ✅ Sucesso

## Cenário 13 — Persistência da exclusão (após reinício 3)

- **Operação executada:** reiniciar a API; depois `GET /chamados/{idA}`
- **Reinício antes deste passo:** **sim (reinício 3)**
- **Resultado esperado:** HTTP 404 (A continua excluído após reinício).
- **Status e resultado observados:** HTTP **404**, `{"mensagem":"Chamado não encontrado"}`.
- **Indicação:** ✅ Sucesso

## Cenário 14 — B permanece após reinício 3

- **Operação executada:** `GET /chamados/{idB}`
- **Reinício antes deste passo:** sim (reinício 3, já realizado)
- **Resultado esperado:** HTTP 200 com B intacto.
- **Status e resultado observados:** HTTP **200**; B intacto.
- **Indicação:** ✅ Sucesso

## Cenário 15 — IDs inexistentes (GET/PUT/DELETE)

- **Operação executada:** `GET /chamados/999999`, `PUT /chamados/999999`, `DELETE /chamados/999999`
- **Reinício antes deste passo:** não
- **Resultado esperado:** 404 nas três operações; nenhum registro alterado.
- **Requisição do PUT (corpo válido):**
```json
{
  "titulo": "x",
  "descricao": "x",
  "solicitante": "x",
  "prioridade": "alta",
  "status": "aberto"
}
```
- **Status e resultado observados:**
  - `GET /chamados/999999` → HTTP **404**, `{"mensagem":"Chamado não encontrado"}`
  - `PUT /chamados/999999` → HTTP **404**, `{"mensagem":"Chamado não encontrado"}`
  - `DELETE /chamados/999999` → HTTP **404**, `{"mensagem":"Chamado não encontrado"}`
- **Indicação:** ✅ Sucesso

## Cenário 16 — Lista final

- **Operação executada:** `GET /chamados`
- **Reinício antes deste passo:** não
- **Resultado esperado:** HTTP 200; lista contém B e não contém A nem 999999.
- **Status e resultado observados:** HTTP **200**; <resumo>.
- **Indicação:** ✅ Sucesso

---

## Como reproduzir

```bash
uv sync --locked
uv run flask --app app init-db   # cria a tabela (não apaga dados existentes)
uv run flask --app app run
```

1. Abrir `http://127.0.0.1:5000/apidocs/` (ou usar Postman/curl).
2. Executar os cenários na ordem, anotando os IDs retornados pelos `POST`.
3. Reiniciar o servidor após a criação, após a atualização e após a exclusão.
4. Para repetir com numeração nova (opcional): parar o servidor, apagar `instance/chamados.sqlite`, rodar `init-db` e iniciar de novo. 