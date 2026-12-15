from itertools import count

from flask import Flask, jsonify, request


def criar_app():
    app = Flask(__name__)
    livros = {
        1: {
            "id": 1,
            "título": "O Senhor dos Anéis - A Sociedade do Anel",
            "autor": "J. R. R. Tolkien",
        },
        2: {
            "id": 2,
            "título": "Harry Potter e a Pedra Filosofal",
            "autor": "J. K. Rowling",
        },
        3: {"id": 3, "título": "Hábitos Atômicos", "autor": "James Clear"},
    }
    proximos_ids = count(max(livros) + 1)

    def ler_livro():
        dados = request.get_json(silent=True)
        if not isinstance(dados, dict):
            return None

        titulo = dados.get("título")
        autor = dados.get("autor")
        if not isinstance(titulo, str) or not isinstance(autor, str):
            return None

        titulo, autor = titulo.strip(), autor.strip()
        if not titulo or not autor:
            return None
        return {"título": titulo, "autor": autor}

    @app.get("/livros")
    def obter_livros():
        return jsonify(list(livros.values()))

    @app.get("/livros/<int:livro_id>")
    def obter_livro(livro_id):
        livro = livros.get(livro_id)
        if livro is None:
            return jsonify(erro="Livro não encontrado."), 404
        return jsonify(livro)

    @app.post("/livros")
    def incluir_livro():
        dados = ler_livro()
        if dados is None:
            return jsonify(erro="Indica um título e um autor no corpo JSON."), 400

        livro_id = next(proximos_ids)
        livro = {"id": livro_id, **dados}
        livros[livro_id] = livro
        return jsonify(livro), 201

    @app.put("/livros/<int:livro_id>")
    def editar_livro(livro_id):
        if livro_id not in livros:
            return jsonify(erro="Livro não encontrado."), 404

        dados = ler_livro()
        if dados is None:
            return jsonify(erro="Indica um título e um autor no corpo JSON."), 400

        livro = {"id": livro_id, **dados}
        livros[livro_id] = livro
        return jsonify(livro)

    @app.delete("/livros/<int:livro_id>")
    def excluir_livro(livro_id):
        if livros.pop(livro_id, None) is None:
            return jsonify(erro="Livro não encontrado."), 404
        return "", 204

    return app
