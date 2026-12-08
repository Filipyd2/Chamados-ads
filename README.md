# chamados-ads

API REST desenvolvida em Python com Flask para cadastro, listagem, consulta, atualização e exclusão de chamados de suporte técnico em memória, documentada com Flasgger (Swagger 2.0) e gerenciada via `uv`.

## Identificação

* **Aluno:** Luiz Filipy Soares da Silva
* **Curso:** Tecnologia em Análise e Desenvolvimento de Sistemas (ADS)
* **Professor:** Jayr Alencar
* **Licença:** MIT

## Pré-requisitos

* Python 3.14 ou superior
* [uv](https://docs.astral.sh/uv/) instalado

## Instalação e Execução

1. **Clone o repositório e entre no diretório:**
   ```bash
   git clone https://github.com/Filipyd2/chamados-ads.git
   cd chamados-ads
   ```

2. **Instale as dependências e crie o ambiente virtual com `uv`:**
   ```bash
   uv sync
   ```

3. **Execute a aplicação:**

   * **Via script do projeto (`pyproject.toml`):**
     ```bash
     uv run chamados-ads
     ```
   * **Ou diretamente via CLI do Flask:**
     ```bash
     uv run flask --app chamados_ads.app run --debug
     ```

## Documentação da API (Swagger 2.0)

Com o servidor em execução, a documentação interativa e a especificação podem ser acessadas nos seguintes endereços:

* **Interface Interativa (Swagger UI):** `http://127.0.0.1:5000/apidocs/`
* **Especificação OpenAPI / Swagger JSON:** `http://127.0.0.1:5000/apispec_1.json`

---

## Detalhamento das Operações Implementadas

### 1. Verificar Status da API — `GET /`
Verifica se o servidor da aplicação está ativo e respondendo corretamente.

* **Resposta (`200 OK`):**
  ```json
  {
    "mensagem": "API funcionando"
  }
  ```

---

### 2. Cadastrar um Chamado — `POST /chamados`
Registra um novo chamado em memória, gerando automaticamente um identificador inteiro único (`id`) e definindo o `status` inicial como `"aberto"`.

* **Corpo da Requisição (`application/json`):**
  * `titulo` *(string, obrigatório)*: Título resumido do problema.
  * `descricao` *(string, obrigatório)*: Detalhamento do chamado.
  * `solicitante` *(string, obrigatório)*: Nome do usuário que abriu o chamado.
  * `prioridade` *(string, obrigatório)*: Nível de urgência (ex.: `baixa`, `media`, `alta`).

  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```

* **Resposta (`201 Created`):**
  ```json
  {
    "id": 1,
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "status": "aberto"
  }
  ```

---

### 3. Listar Chamados — `GET /chamados`
Retorna todos os chamados atualmente armazenados em memória. Caso nenhum chamado tenha sido cadastrado, retorna uma lista vazia (`[]`).

* **Resposta (`200 OK`):**
  ```json
  [
    {
      "id": 1,
      "titulo": "Impressora sem conexão",
      "descricao": "A impressora do laboratório não aparece na rede.",
      "solicitante": "Ana",
      "prioridade": "media",
      "status": "aberto"
    }
  ]
  ```

---

### 4. Consultar Chamado por Identificador — `GET /chamados/{id}`
Busca e retorna os dados de um chamado específico a partir do seu `id`.

* **Parâmetro de Caminho:**
  * `id` *(integer, obrigatório)*: Identificador único do chamado.
* **Resposta de Sucesso (`200 OK`):** Retorna o objeto JSON correspondente ao chamado.
* **Resposta de Erro (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

---

### 5. Atualizar Chamado — `PUT /chamados/{id}`
Atualiza todos os campos editáveis de um chamado existente, preservando o seu `id` original sem afetar os demais registros.

* **Parâmetro de Caminho:**
  * `id` *(integer, obrigatório)*: Identificador único do chamado a ser atualizado.
* **Corpo da Requisição (`application/json`):**
  * `titulo` *(string, obrigatório)*
  * `descricao` *(string, obrigatório)*
  * `solicitante` *(string, obrigatório)*
  * `status` *(string, obrigatório)*: Situação atual (ex.: `aberto`, `em_andamento`, `concluido`).
  * `prioridade` *(string, obrigatório)*

  ```json
  {
    "titulo": "Impressora sem conexão na rede",
    "descricao": "Driver reinstalado, aguardando validação no laboratório.",
    "solicitante": "Ana",
    "status": "em_andamento",
    "prioridade": "alta"
  }
  ```

* **Resposta de Sucesso (`200 OK`):** Retorna o objeto JSON atualizado com o mesmo `id`.
* **Resposta de Erro (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

---

### 6. Excluir Chamado — `DELETE /chamados/{id}`
Remove permanentemente um chamado da memória a partir do seu identificador.

* **Parâmetro de Caminho:**
  * `id` *(integer, obrigatório)*: Identificador único do chamado a ser removido.
* **Resposta de Sucesso (`204 No Content`):** Retorna resposta vazia (sem corpo).
* **Resposta de Erro (`404 Not Found`):**
  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

---

## Registro de Testes

Os resultados da execução manual do roteiro de testes via Swagger UI estão documentados em [`TESTES.md`](TESTES.md).