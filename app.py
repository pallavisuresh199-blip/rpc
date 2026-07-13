<<<<<<< HEAD
from flask import Flask, redirect, render_template, url_for 
import random
from flask import request
from flask import session
app = Flask(__name__)
app.secret_key = 'rock,paper,scissors'
choices = ['rock', 'paper', 'scissors']
def get_winner(user, computer):
    if user == computer:
        return 'Draw!'
        
    if(
        (user == 'rock' and computer == 'scissors') or
        (user == 'paper' and computer == 'rock') or
        (user == 'scissors' and computer == 'paper')
    ):
        return 'user wins!'
    return 'computer wins!'
@app.route('/')
def home():
    if 'wins' not in session:
        session['wins'] = 0
        session['losses'] = 0
        session['draws'] = 0
    return render_template('index.html', session=session)
@app.route('/play', methods=['POST'])
def play():
    user_choice = request.form['move']
    computer_choice = random.choice(choices)
    winner = get_winner(user_choice, computer_choice)
    if winner == 'user wins!':
        session['wins'] += 1
    elif winner == 'computer wins!':
        session['losses'] += 1
    else:
        session['draws'] += 1
    return render_template('results.html', user_choice=user_choice, computer_choice=computer_choice, winner=winner, session=session)
@app.route('/reset')
def reset():
    session['wins'] = 0
    session['losses'] = 0       
    session['draws'] = 0
    return redirect(url_for('home'))

=======
from flask import Flask, render_template, request
from models import db, User
app=Flask(__name__)
app.config['SECRET_KEY'] = 'notesapp'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/register/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        new_user = User(username=username, email=email, password=password)
        db.session.add(new_user)
        db.session.commit()
        return 'User registered successfully!'
    return render_template('register.html')

with app.app_context():
    db.create_all()
>>>>>>> 97cb7de18e6bd48e7eb23facd5ff0a362fba4c90


if __name__ == '__main__':
    app.run(debug=True)