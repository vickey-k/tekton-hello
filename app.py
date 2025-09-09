from flask import Flask
app = Flask(name)

@app.route("/")
def hello():
    return "Hello from Tekton on OpenShift!", 200

if name == "main":
    app.run(host='0.0.0.0', port=8080)