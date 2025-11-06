from flask import Flask, render_template, redirect, url_for, flash, request
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from forms import ItemForm, LoginForm, RegistrationForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret'
import os

# preferovaná cesta do instance/ (sdílený bind); pokud není dostupná, použij fallback
try:
    os.makedirs('instance', exist_ok=True)
    test_path = os.path.join('instance', 'app.db')
    # pokusit se otevřít soubor pro zápis
    with open(test_path, 'a'):
        pass
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/app.db'
except Exception:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from extensions import db
db.init_app(app)
migrate = Migrate(app, db)

login_manager = LoginManager(app)
login_manager.login_view = 'login'

from models import Item, User


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Do not auto-create tables on import; use Flask-Migrate (flask db upgrade) to manage schema


@app.route('/')
def index():
    items = Item.query.order_by(Item.id.desc()).all()
    return render_template('index.html', items=items)


@app.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = ItemForm()
    if form.validate_on_submit():
        item = Item(name=form.name.data, description=form.description.data)
        db.session.add(item)
        db.session.commit()
        flash('Položka přidána', 'success')
        return redirect(url_for('index'))
    return render_template('add.html', form=form)


@app.route('/delete/<int:item_id>', methods=['POST'])
@login_required
def delete(item_id):
    item = Item.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    flash('Položka smazána', 'info')
    return redirect(url_for('index'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash('Email už existuje', 'warning')
            return redirect(url_for('register'))
        user = User(email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registrováno, můžete se přihlásit', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        flash('Špatné přihlašovací údaje', 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
