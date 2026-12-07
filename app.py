import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)

PASTA_IMAGENS = os.path.join(app.root_path, "static", "images")
os.makedirs(PASTA_IMAGENS, exist_ok=True)
EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "gif", "webp"}

def arquivo_permitido(nome_arquivo):
    return "." in nome_arquivo and nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS

@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        arquivos = request.files.getlist("fotos")
        for arquivo in arquivos:
            if arquivo and arquivo.filename != "" and arquivo_permitido(arquivo.filename):
                nome_seguro = secure_filename(arquivo.filename)
                arquivo.save(os.path.join(PASTA_IMAGENS, nome_seguro))
        return redirect(url_for("inicio"))

    imagens = [
        f for f in os.listdir(PASTA_IMAGENS)
        if arquivo_permitido(f)
    ]

    return render_template("index.html", imagens=imagens)

if __name__ == "__main__":
    app.run(debug=True)