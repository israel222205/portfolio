# Importar
from flask import Flask, render_template,request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'chavesegura'

feedbacks = []

# Conteúdo da página
@app.route('/', methods=['GET', 'POST'])
def index():
    button_python = None

    if request.method == 'POST':
        #habilidades
        button_python = request.form.get('button_python')

        #formulario
        email = request.form.get('email')
        texto = request.form.get('text')

        if email and texto:
            feedback = {
                'email': email,
                'texto': texto
            }
            feedbacks.append(feedback)

            #mensagem de sucesso
            flash('Feedback Enviado com sucesso!', 'successs')
            return redirect(url_for('index'))

    return render_template('index.html', button_python=button_python, feedbacks=feedbacks)


# Habilidades Dinâmicas
# @app.route('/', methods=['POST'])
# def process_form():
#     button_python = request.form.get('button_python')
#     return render_template('index.html', button_python=button_python)


if __name__ == "__main__":
    app.run(debug=True)
