from flask import Flask, flash, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = 'my_secret_key_is_absolut_jiu_ji_tae'
app.config['JSON_AS_ASCII'] = False
app.config['ENCODING'] = 'utf-8'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/registration', methods = ['POST'])
def registration():
    login = request.form.get('login')
    password = request.form.get('password')
