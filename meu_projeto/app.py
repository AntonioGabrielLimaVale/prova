from flask import Flask, request, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/test'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'supersecreta'  

db = SQLAlchemy(app)

class Telefone(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    descricao = db.Column(db.String(255), nullable=False)
    preco = db.Column(db.Float, nullable=False)

    def __init__(self, descricao, preco):
        self.descricao = descricao
        self.preco = preco

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('formulario.html')

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    descricao = request.form['descricao']
    preco = request.form['preco']

    novo_telefone = Telefone(descricao=descricao, preco=preco)
    db.session.add(novo_telefone)
    db.session.commit()

    flash('Produto cadastrado com sucesso!', 'success')
    return redirect(url_for('sucesso'))

@app.route('/sucesso')
def sucesso():
    return '<h1>Produto cadastrado com sucesso!</h1>'

if __name__ == '__main__':
    app.run(debug=True)