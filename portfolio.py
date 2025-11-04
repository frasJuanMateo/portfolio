from flask import Flask, render_template
from flask_cors import CORS
#from flask_login import LoginManager
from py.rutas import rutas

app = Flask(__name__)
CORS(app)

app.register_blueprint(rutas)
app.config['SECRET_KEY'] = 'clave_super_secreta'
"""app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:123456@localhost/tienda_online'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


login_manager = LoginManager(app)
login_manager.login_view = 'rutas.login'

@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))"""

if __name__ == "__main__":
    app.run(debug=True)