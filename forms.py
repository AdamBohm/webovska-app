from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length
from wtforms.validators import Email, EqualTo


class ItemForm(FlaskForm):
    name = StringField('Název', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Popis', validators=[Length(max=1000)])
    submit = SubmitField('Uložit')


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=200)])
    password = StringField('Heslo', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Přihlásit')


class RegistrationForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=200)])
    password = StringField('Heslo', validators=[DataRequired(), Length(min=6)])
    password2 = StringField('Heslo znovu', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Registrovat')
