from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu Site Incrível",
        mensagem="Bem-vindo!",
        clima="Ensolarado",
        autor="Dudu F. Barreto"
    )

if __name__ == "__main__":
    app.run(debug=True)