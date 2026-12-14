import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

ORDERS = [
    {"id": 1, "item": "steel rebar", "qty": 40},
    {"id": 2, "item": "ready-mix concrete", "qty": 12},
    {"id": 3, "item": "waterproofing membrane", "qty": 8},
]


@app.get("/")
def index():
    # host and pid show which server and which Gunicorn worker answered
    return jsonify(service="orders-api", host=socket.gethostname(), pid=os.getpid())


@app.get("/health")
def health():
    return jsonify(status="healthy")


@app.get("/orders")
def orders():
    return jsonify(ORDERS)
