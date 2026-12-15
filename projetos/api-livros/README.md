# API de livros

Exemplo de uma API REST com Flask. O catálogo começa com três livros de exemplo. Os dados ficam em memória e voltam ao estado inicial sempre que o servidor reinicia.

## Executar localmente

A partir desta pasta, com Python 3.10 ou superior, corre os comandos abaixo no macOS ou Linux.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app:criar_app run
```

No Windows PowerShell, ativa o ambiente com `.venv\Scripts\Activate.ps1`.

## Rotas

| Método | Rota | Resultado |
| --- | --- | --- |
| `GET` | `/livros` | Lista os livros (`200`). |
| `GET` | `/livros/<id>` | Devolve um livro (`200`). |
| `POST` | `/livros` | Adiciona um livro e atribui-lhe um ID (`201`). |
| `PUT` | `/livros/<id>` | Atualiza o título e o autor (`200`). |
| `DELETE` | `/livros/<id>` | Remove um livro (`204`). |

O `POST` e o `PUT` esperam um corpo JSON com `título` e `autor`. Dados inválidos devolvem `400`. Um ID desconhecido devolve `404` nas rotas que recebem um ID.

```bash
curl http://127.0.0.1:5000/livros
curl http://127.0.0.1:5000/livros \
  -H 'Content-Type: application/json' \
  --data '{"título":"Ensaio sobre a Cegueira","autor":"José Saramago"}'
```
