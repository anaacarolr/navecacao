# importar bibbliotecas
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route("/pessoa")
def func_pessoa():
    return render_template('pessoa.html')

@app.route("/animal")
def func_animal():
    return render_template('animal.html')


if __name__ == '__main__':
    app.run(debug=True)