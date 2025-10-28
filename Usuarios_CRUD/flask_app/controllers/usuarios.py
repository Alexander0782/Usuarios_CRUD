from flask import render_template, request, redirect, Blueprint
from flask_app.models.usuario import Usuario

usuarios_blueprint = Blueprint('usuarios', __name__, url_prefix='/')

@usuarios_blueprint.route('/')
def index():
	users = Usuario.get_all()
	return render_template("index.html", all_users=users)

@usuarios_blueprint.route('/new')
def new_user_form():
	return render_template("new.html")

@usuarios_blueprint.route('/create', methods=['POST'])
def create_user():
	data = {
		'first_name': request.form['first_name'],
		'last_name': request.form['last_name'],
		'email': request.form['email']
	}
	Usuario.save(data)
	return redirect('/')

@usuarios_blueprint.route('/show/<int:user_id>')
def show_user(user_id):
	user = Usuario.get_one(user_id)
	return render_template("show.html", user=user)

@usuarios_blueprint.route('/edit/<int:user_id>')
def edit_user(user_id):
	user = Usuario.get_one(user_id)
	return render_template("edit.html", user=user)

@usuarios_blueprint.route('/update/<int:user_id>', methods=['POST'])
def update_user(user_id):
	data = {
		'id': user_id,
		'first_name': request.form['first_name'],
		'last_name': request.form['last_name'],
		'email': request.form['email']
	}
	Usuario.update(data)
	return redirect(f'/show/{user_id}')

@usuarios_blueprint.route('/delete/<int:user_id>')
def delete_user(user_id):
	Usuario.delete(user_id)
	return redirect('/')
