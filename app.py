from flask import Flask, render_template, request, redirect, session, send_file
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from docx import Document
import io

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///survey.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String(80), unique=True)
    password=db.Column(db.String(255))
    role=db.Column(db.String(20))

@app.route('/')
def home():
    return redirect('/login')

@app.route('/init')
def init():
    db.create_all()
    if not User.query.filter_by(username='teacher').first():
        db.session.add(User(username='teacher', password=generate_password_hash('teacher123'), role='teacher'))
        db.session.commit()
    return 'Initialized'

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        u=User.query.filter_by(username=request.form['username']).first()
        if u and check_password_hash(u.password, request.form['password']):
            session['user']=u.username
            session['role']=u.role
            return redirect('/dashboard')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if session.get('role')=='teacher':
        return render_template('teacher.html')
    return render_template('student.html')

if __name__ == '__main__':
    app.run()