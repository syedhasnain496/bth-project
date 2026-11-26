from flask import Flask
app = Flask(__name__)
@app.get("/")
def home():
    return {'app': 'budget-planner', 'status': 'ok'}
@app.get("/health")
def health():
    return {'healthy': True}
