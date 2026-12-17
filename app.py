from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes, localizar, registrar

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def painel():
    aviso = None
    minutos = minutos_restantes(faixas)

    if request.method == "POST":

        aviso = "pendente"

    return render_template("painel.html", faixas=faixas, minutos=minutos, aviso=aviso)


if __name__ == "__main__":
    app.run()
