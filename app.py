from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1> Dockerized Web App </h1>
    <p>Это простое web-приложение,
запущенное внутри Docker-контейнера.</p>
    <p>Проект сделан для практики Docker,
    Flask и базового деплоя приложения.</p>
    """


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)