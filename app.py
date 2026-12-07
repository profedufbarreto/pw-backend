from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista em memória para armazenar as tarefas enquanto o servidor roda
tarefas = [
    {"id": 1, "descricao": "Revisar rotas no Flask", "prioridade": "Alta", "concluida": True},
    {"id": 2, "descricao": "Praticar Jinja2 com listas", "prioridade": "Média", "concluida": False},
]

@app.route("/", methods=["GET", "POST"])
def index():
    # Adicionar nova tarefa (POST)
    if request.method == "POST":
        descricao = request.form.get("descricao", "").strip()
        prioridade = request.form.get("prioridade", "Média")

        if descricao:
            novo_id = tarefas[-1]["id"] + 1 if tarefas else 1
            tarefas.append({
                "id": novo_id,
                "descricao": descricao,
                "prioridade": prioridade,
                "concluida": False
            })
        return redirect(url_for("index"))

    # Filtrar por prioridade via URL: /?prioridade=Alta (GET)
    filtro = request.args.get("prioridade", "Todas")
    if filtro != "Todas":
        tarefas_exibidas = [t for t in tarefas if t["prioridade"] == filtro]
    else:
        tarefas_exibidas = tarefas

    return render_template(
        "index.html",
        tarefas=tarefas_exibidas,
        filtro_atual=filtro
    )

# Rota dinâmica para alternar status (concluída / pendente)
@app.route("/concluir/<int:tarefa_id>")
def concluir(tarefa_id):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefa["concluida"] = not tarefa["concluida"]
            break
    return redirect(url_for("index"))

# Rota dinâmica para remover tarefa pelo ID
@app.route("/excluir/<int:tarefa_id>")
def excluir(tarefa_id):
    global tarefas
    tarefas = [t for t in tarefas if t["id"] != tarefa_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)