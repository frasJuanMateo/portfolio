from flask import Blueprint, render_template, redirect, url_for, flash, send_file, make_response, request
from werkzeug.utils import secure_filename
import io
#from flask_login import login_user, logout_user, login_required, current_user
#from py.forms import RegistroForm, LoginForm, ProductoForm

rutas = Blueprint('rutas', __name__)

@rutas.route('/', methods=['GET', 'POST'])
def main():
    return render_template('index.html')