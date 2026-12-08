# Registro de Testes Manuais — CRUD de Chamados (Swagger UI)

* **Estudante:** Luiz Filipy Soares da Silva
* **Ambiente:** Servidor local Flask (`http://127.0.0.1:5000/apidocs/`)
* **Estado Inicial:** Servidor recém-iniciado, lista em memória vazia (`[]`).

---

## Passo 1 — Listar sem registros

* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` e array vazio (`[]`).
* **Status e resultado observados:** HTTP `200`, corpo retornado: `[]`.
* **Indicação:** Sucesso

---

## Passo 2 — Cadastrar dois chamados diferentes

### Cadastro A
* **Operação executada:** `POST /chamados`
* **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```
* **Resultado esperado:** Status HTTP `201`, ID único gerado e `status` inicial igual a `"aberto"`.
* **Status e resultado observados:** HTTP `201`, retornado:
  ```json
  {
    "descricao": "A impressora do laboratório não aparece na rede.",
    "id": 1,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
  ```
* **Indicação:** Sucesso

### Cadastro B
* **Operação executada:** `POST /chamados`
* **JSON enviado:**
  ```json
  {
    "titulo": "Projetor sem imagem",
    "descricao": "Projetor da sala 04 não reconhece o cabo HDMI.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```
* **Resultado esperado:** Status HTTP `201`, ID distinto do primeiro e `status` inicial igual a `"aberto"`.
* **Status e resultado observados:** HTTP `201`, retornado:
  ```json
  {
    "descricao": "Projetor da sala 04 não reconhece o cabo HDMI.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Projetor sem imagem"
  }
  ```
* **Indicação:** Sucesso

---

## Passo 3 — Listar os chamados

* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` contendo os dois registros cadastrados.
* **Status e resultado observados:** HTTP `200`, array JSON com os chamados de `id: 1` e `id: 2`.
* **Indicação:** Sucesso

---

## Passo 4 — Consultar cada chamado pelo ID

### Consulta do Primeiro Chamado
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status HTTP `200` e dados correspondentes ao chamado `1`.
* **Status e resultado observados:** HTTP `200`, objeto JSON do chamado `id: 1` ("Impressora sem conexão").
* **Indicação:** Sucesso

### Consulta do Segundo Chamado
* **Operação executada:** `GET /chamados/2`
* **Resultado esperado:** Status HTTP `200` e dados correspondentes ao chamado `2`.
* **Status e resultado observados:** HTTP `200`, objeto JSON do chamado `id: 2` ("Projetor sem imagem").
* **Indicação:** Sucesso

---

## Passo 5 — Atualizar o primeiro chamado

* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
  ```json
  {
    "titulo": "Impressora sem conexão na rede",
    "descricao": "Driver reinstalado, aguardando validação no laboratório.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }
  ```
* **Resultado esperado:** Status HTTP `200`, preservando `id: 1` e atualizando os campos enviados.
* **Status e resultado observados:** HTTP `200`, retornado:
  ```json
  {
    "descricao": "Driver reinstalado, aguardando validação no laboratório.",
    "id": 1,
    "prioridade": "alta",
    "solicitante": "Ana",
    "status": "em_andamento",
    "titulo": "Impressora sem conexão na rede"
  }
  ```
* **Indicação:** Sucesso

---

## Passo 6 — Consultar os dois chamados novamente

* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Primeiro chamado atualizado e segundo chamado preservado sem alterações.
* **Status e resultado observados:** HTTP `200` em ambos; chamado `1` com `status: "em_andamento"` e `prioridade: "alta"`, e chamado `2` intacto com `status: "aberto"`.
* **Indicação:** Sucesso

---

## Passo 7 — Excluir o primeiro chamado

* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** Status HTTP `204`, sem corpo na resposta.
* **Status e resultado observados:** HTTP `204` (`No Content`), corpo vazio.
* **Indicação:** Sucesso

---

## Passo 8 — Consultar o chamado excluído

* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status HTTP `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** HTTP `404`, corpo retornado:
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```
* **Indicação:** Sucesso

---

## Passo 9 — Listar novamente

* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status HTTP `200` contendo apenas o segundo chamado (`id: 2`).
* **Status e resultado observados:** HTTP `200`, array JSON contendo exclusivamente o chamado `id: 2`.
* **Indicação:** Sucesso

---

## Passo 10 — Atualizar e excluir um ID inexistente

### Atualização de ID Inexistente
* **Operação executada:** `PUT /chamados/999`
* **JSON enviado:**
  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Tentativa de atualização de registro inexistente.",
    "solicitante": "Ana",
    "status": "aberto",
    "prioridade": "baixa"
  }
  ```
* **Resultado esperado:** Status HTTP `404` sem alterar os registros existentes.
* **Status e resultado observados:** HTTP `404`, corpo `{"mensagem": "Chamado não encontrado"}`. Chamado `id: 2` permaneceu inalterado.
* **Indicação:** Sucesso

### Exclusão de ID Inexistente
* **Operação executada:** `DELETE /chamados/999`
* **Resultado esperado:** Status HTTP `404` sem alterar os registros existentes.
* **Status e resultado observados:** HTTP `404`, corpo `{"mensagem": "Chamado não encontrado"}`. Chamado `id: 2` permaneceu inalterado.
* **Indicação:** Sucesso