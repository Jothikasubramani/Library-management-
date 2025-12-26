from flask import Flask
from management.routes import management

app = Flask(__name__)
app.register_blueprint(management)

if __name__ == "__main__":
    app.run(debug=True)
