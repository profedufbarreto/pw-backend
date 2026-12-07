from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu site com CSS",
        mensagem="Estilização carregada diretamente da pasta static.",
        autor="Dudu F. Barreto"
    )

@app.route("/calculadora", methods=["GET", "POST"])
def calculadora():
    resultado = None

    if request.method == "POST":
        valor_hora = float(request.form.get("valor_hora", 0))
        horas_semana = float(request.form.get("horas_semana", 0))
        celsius = float(request.form.get("celsius", 0))

        salario_semanal = valor_hora * horas_semana
        salario_mensal = salario_semanal * 4
        kelvin = celsius + 273.15
        fahrenheit = (celsius * 1.8) + 32

        resultado = {
            "salario_semanal": salario_semanal,
            "salario_mensal": salario_mensal,
            "celsius": celsius,
            "kelvin": kelvin,
            "fahrenheit": fahrenheit
        }

    return render_template("calculadora.html", resultado=resultado)

@app.route("/imc", methods=["GET", "POST"])
def imc():
    resultado = None

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        peso = float(request.form.get("peso", 0))
        altura = float(request.form.get("altura", 0))

        if altura > 0:
            valor_imc = peso / (altura ** 2)

            if valor_imc < 18.5:
                classificacao = "Abaixo do peso"
                cor = "#2980b9"
            elif valor_imc < 25.0:
                classificacao = "Peso normal"
                cor = "#27ae60"
            elif valor_imc < 30.0:
                classificacao = "Sobrepeso"
                cor = "#f39c12"
            else:
                classificacao = "Obesidade"
                cor = "#c0392b"

            resultado = {
                "nome": nome,
                "imc": valor_imc,
                "classificacao": classificacao,
                "cor": cor
            }

    return render_template("imc.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)