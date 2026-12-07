from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Meu Site com CSS",
        mensagem="Estilização carregada diretamente da pasta static.",
        autor="Eduardo"
    )

@app.route("/calculadora", methods=["GET", "POST"])
def calculadora():
    resultado = None

    if request.method == "POST":
        # Captura os valores digitados nos campos do formulário HTML
        valor_hora = float(request.form.get("valor_hora", 0))
        horas_semana = float(request.form.get("horas_semana", 0))
        celsius = float(request.form.get("celsius", 0))

        # Cálculos no back-end
        salario_semanal = valor_hora * horas_semana
        salario_mensal = salario_semanal * 4
        kelvin = celsius + 273.15
        fahrenheit = (celsius * 1.8) + 32

        # Empacota tudo em um dicionário para enviar ao template
        resultado = {
            "salario_semanal": salario_semanal,
            "salario_mensal": salario_mensal,
            "celsius": celsius,
            "kelvin": kelvin,
            "fahrenheit": fahrenheit
        }

    return render_template("calculadora.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)