from flask import Flask, jsonify

app = Flask(__name__)


def add(a: int, b: int) -> int:
    return a + b


def classify_temperature(temperature: float) -> str:
    if temperature < 0:
        return "Kylmä"
    if temperature < 20:
        return "Viileä"
    return "Lämmin"


@app.get("/")
def index():
    return jsonify(
        {
            "message": "Demo CI/CD toimii",
            "service": "demo-ci",
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/add/<int:a>/<int:b>")
def add_route(a: int, b: int):
    return jsonify(
        {
            "a": a,
            "b": b,
            "result": add(a, b),
        }
    )


@app.get("/temperature/<float:temperature>")
def temperature_route(temperature: float):
    return jsonify(
        {
            "temperature": temperature,
            "classification": classify_temperature(temperature),
        }
    )
    