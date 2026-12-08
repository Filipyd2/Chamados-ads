from flasgger import Swagger
from flask import Flask, jsonify, request

app = Flask(__name__)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API Chamados ADS",
        "description": "API REST em memória para cadastro, consulta, atualização e exclusão de chamados de suporte técnico.",
        "version": "0.1.0",
    },
    "tags": [
        {
            "name": "Status",
            "description": "Verificação de disponibilidade da API",
        },
        {
            "name": "Chamados",
            "description": "Operações CRUD para gerenciamento de chamados",
        },
    ],
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

chamados: list[dict] = []
proximo_id: int = 1


@app.get("/")
def inicio():
    """
    Verifica o status de funcionamento da API
    ---
    tags:
      - Status
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API funcionando
    """
    return jsonify({"mensagem": "API funcionando"}), 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastra um novo chamado de suporte
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do chamado a ser criado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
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
    responses:
      201:
        description: Chamado cadastrado com sucesso
        schema:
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
    global proximo_id
    dados = request.get_json()

    novo_chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(novo_chamado)
    proximo_id += 1

    return jsonify(novo_chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Lista todos os chamados cadastrados em memória
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados cadastrados (retorna [] se não houver registros)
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
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def obter_chamado(id: int):
    """
    Consulta um chamado específico pelo seu identificador
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Dados do chamado encontrado
        schema:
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
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:id>")
def atualizar_chamado(id: int):
    """
    Atualiza os dados de um chamado existente preservando o ID
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado a ser atualizado
      - in: body
        name: body
        required: true
        description: Campos editáveis do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão na rede Wi-Fi
            descricao:
              type: string
              example: Cabo de rede reconectado, aguardando teste de impressão.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão na rede Wi-Fi
            descricao:
              type: string
              example: Cabo de rede reconectado, aguardando teste de impressão.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:id>")
def excluir_chamado(id: int):
    """
    Remove um chamado existente pelo seu identificador
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado a ser excluído
    responses:
      204:
        description: Chamado removido com sucesso (sem conteúdo no corpo)
      404:
        description: Chamado não encontrado
        produces:
          - application/json
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id:
            chamados.pop(indice)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404