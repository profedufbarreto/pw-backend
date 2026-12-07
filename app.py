from flask import Flask, render_template

app = Flask(__name__)

@app.route("/turma")
def turma():
    alunos = ["Ana", "Bruno", "Carlos", "Diana", "Eduardo"]
    info = {
        "curso": "Programação Web",
        "turno": "Manhã",
        "total": len(alunos)
    }
    return render_template("turma.html", alunos=alunos, info=info)

if __name__ == "__main__":
    app.run(debug=True)