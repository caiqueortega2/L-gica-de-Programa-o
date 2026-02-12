from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista para armazenar os produtos
produtos = []

@app.route('/')
def index():
    return render_template('index.html', produtos=produtos)

@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    if request.method == 'POST':
        nome = request.form['nome']
        preco = request.form['preco']
        descricao = request.form['descricao']
        if nome and preco:
            produtos.append({'nome': nome, 'preco': preco, 'descricao': descricao})
            return redirect(url_for('index'))
    return render_template('cadastrar.html')

if __name__ == '__main__':
    app.run(debug=True)