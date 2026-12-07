from flask import Flask, render_template

app = Flask(__name__)

@app.route("/folha")
def folha():
    equipe = [
        {"nome": "Carlos", "cargo": "Desenvolvedor", "horas": 44, "valor_hora": 50.00},
        {"nome": "Mariana", "cargo": "Designer UI", "horas": 38, "valor_hora": 45.00},
        {"nome": "Roberto", "cargo": "Suporte TI", "horas": 40, "valor_hora": 35.00},
        {"nome": "Fernanda", "cargo": "Analista QA", "horas": 46, "valor_hora": 48.00}
    ]
    return render_template("folha.html", equipe=equipe)

if __name__ == "__main__":
    app.run(debug=True)