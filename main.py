from flask import Flask, render_template, request, redirect
from datetime import datetime 

app = Flask(__name__)
recados = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nome = request.form.get('nome')
        texto = request.form.get('recado')

        if texto:
            hora_atual = datetime.now().strftime("%H:%M")

            if not nome:
                nome = "Anônimo"

            novo_recado = {
                'nome': nome,
                'texto': texto,
                'hora': hora_atual
            }

            recados.insert(0, novo_recado)

        return redirect('/')

    return render_template('index.html', recados=recados)

@app.route('/limpar')
def limpar():
    recados.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)