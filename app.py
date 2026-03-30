from flask import Flask
from config.config import Config
from config.db import db
from controllers.contact_controller import create_blueprint

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(create_blueprint(), url_prefix='/')

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)