from flask import Flask
app = Flask(__name__)
@app.get("/")
def home():
    return {'app': 'expense-tracker', 'status': 'v2'}
@app.get("/health")
def health():
    return {'healthy': True}
