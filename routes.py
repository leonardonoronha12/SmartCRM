from main import app
from flask import render_template,request
from models import Clientes, session


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        clienteid = request.form.get("id")
        cliente = session.query(Clientes).filter_by(id=clienteid).first()

        if cliente is None:
            session.delete(cliente)
            session.commit()  
            return "Cliente não encontrado!"
        return render_template("index.html", clientes=clientes)
    
@app.route("/painel")
def painel():
    return "Bem-vindo ao painel!"

## Cadastrar

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form.get("nome")
    print(nome)
    clientes = Clientes(nome=nome, sobrenome="", Empresa="", email="")
    session.add(clientes)
    session.commit()

    return "Cliente cadastrado com sucesso!"

## Editar

@app.route("/Editar", methods=["POST"])
def editar():
    clienteid = request.form.get("id")
    cliente = session.query(Clientes).filter_by(id=clienteid).first()
    nome = cliente.nome
    empresa = cliente.Empresa
    status = cliente.Status
    print(f"Cliente: {nome}, Empresa: {empresa}, Status: {status}")
    return render_template("editarCliente.html", cliente=cliente)

## Toast-cliente

@app.route("/toast-cliente", methods=["POST"])
def toast_cliente():
    clienteid = request.form.get("id")
    cliente = session.query(Clientes).filter_by(id=clienteid).first()
    cliente.nome = request.form.get("nome")
    cliente.Empresa = request.form.get("empresa")
    cliente.Status = request.form.get("status") == "True"
    session.commit()
    return "Cliente atualizado com sucesso!"