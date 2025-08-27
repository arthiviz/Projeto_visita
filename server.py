from flask import *

app = Flask(__name__)


@app.route('/')
def pagina_login():
    return render_template('login.html')

@app.route('/pagina_inicial')
def pagina_inicial():
    return render_template('index.html')

@app.route('/cadastro_visita')
def cadastro_visita():
    return render_template('cadastro_visita.html')

@app.route('/cadastro_pessoa')
def cadastro_pessoa():
    return render_template('cadastro_pessoa.html')

@app.route('/cadastro_veiculo')
def cadastro_veiculo():
    return render_template('cadastro_veiculo.html')

if __name__ == '__main__':
    app.run(host= "0.0.0.0", debug = True , port = 80)