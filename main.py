import random
from flask import Flask

app = Flask(__name__)

facts_list = [
    "A maioria das pessoas que sofre de dependência tecnológica sente um forte estresse quando fica fora da área de cobertura da rede ou não pode usar seus dispositivos.",
    "De acordo com um estudo realizado em 2018, mais de 50% das pessoas entre 18 e 34 anos se consideram dependentes de seus smartphones.",
    "O estudo da dependência tecnológica é uma das áreas mais relevantes da pesquisa científica moderna.",
    "Segundo um estudo de 2019, mais de 60% das pessoas respondem a mensagens de trabalho em seus smartphones dentro de 15 minutos após saírem do trabalho.",
    "Uma forma de combater a dependência tecnológica é buscar atividades que tragam prazer e melhorem o humor longe das telas.",
    "As redes sociais possuem pontos positivos e negativos, e devemos estar cientes de ambos ao utilizar essas plataformas.",
]


@app.route("/")
def inicio():
    fato_aleatorio = random.choice(facts_list)
    return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Meu Site em Flask</title>
            <style>
                body {{
                    background: #111;
                    color: white;
                    text-align: center;
                    font-family: sans-serif;
                    margin: 0;
                    padding: 40px 20px;
                }}
                .caixa-fato {{
                    max-width: 700px;
                    margin: 24px auto;
                    padding: 20px;
                    background: #1e1e1e;
                    border: 1px solid #333;
                    border-radius: 8px;
                }}
                a {{
                    color: #0f0;
                    text-decoration: none;
                    margin: 0 12px;
                }}
                a:hover {{
                    text-decoration: underline;
                }}
            </style>
        </head>
        <body>
            <h1>Meu Site em Flask</h1>
            <div class="caixa-fato">
                <h2>Fato Aleatório sobre Dependência Tecnológica</h2>
                <p>{fato_aleatorio}</p>
            </div>
            <p>
                <a href="/">Novo fato</a>
                <a href="/doom">Jogar DOOM agora</a>
            </p>
        </body>
        </html>
    """


@app.route("/doom")
def doom():
    return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>DOOM no Flask</title>
            <style>
                body {
                    background: #111;
                    color: white;
                    text-align: center;
                    font-family: sans-serif;
                    margin: 0;
                    padding: 20px;
                }
                iframe {
                    width: 800px;
                    height: 550px;
                    border: 2px solid #444;
                }
            </style>
        </head>
        <body>
            <h1>DOOM (1993)</h1>
            <iframe src="https://thedoggybrad.github.io/doom_on_js-dos/" allowfullscreen></iframe>
            <p><a href="/" style="color: #0f0;">Voltar para o Início</a></p>
        </body>
        </html>
    """


if __name__ == "__main__":
    app.run(debug=True)