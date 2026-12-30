from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'secret123'

# Temporary user storage (for project purpose)
users = {}

# Riddles for 10 levels
riddles = [
    ("I speak without a mouth and hear without ears.", "echo"),
    ("I have keys but no locks.", "piano"),
    ("What has hands but can’t clap?", "clock"),
    ("The more you take, the more you leave behind.", "footsteps"),
    ("I’m tall when young, short when old.", "candle"),
    ("What has an eye but cannot see?", "needle"),
    ("What gets wetter the more it dries?", "towel"),
    ("Head, tail, no body.", "coin"),
    ("Travels world but stays corner.", "stamp"),
    ("Must break before use.", "egg")
]

# ------------------ ROUTES ------------------

# Index page
@app.route('/')
def index():
    return render_template('index.html')


# Home page after login
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect('/login')
    return render_template('home.html')


# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        users[username] = password
        return redirect('/login')

    return render_template('register.html')


# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user'in session:
        return redirect('/home')
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if users.get(username) == password:
            session['user'] = username
            return redirect('/home')
        else:
            return "Invalid Username or Password"

    return render_template('login.html')


# Start Game page
@app.route('/start')
def start():
    if 'user' not in session:
        return redirect('/login')
    
    session['level'] = 1
    session['score'] = 0

    return render_template('start.html')


# Level Logic (handles all 10 levels)
@app.route('/level', methods=['GET', 'POST'])
def level():
    if 'user' not in session:
        return redirect('/login')

    if 'level'not in session:
        return redirect('/start')
    
    level = session['level']

    # If completed all levels
    if level > 10:
        return redirect('/win')

    question, answer = riddles[level - 1]

    if request.method == 'POST':
        user_answer = request.form.get('answer').lower().strip()

        if user_answer == answer:
            session['score'] += 10
            session['level'] += 1
            return redirect('/level')
        else:
            return render_template(
                'level.html',
                question=question,
                level=level,
                score=session['score'],
                error=" Wrong Answer! Try again..."
            )

    return render_template(
        'level.html',
        question=question,
        level=level,
        score=session['score']
    )


# Win page
@app.route('/win')
def win():
    if 'user' not in session:
        return redirect('/login')

    return render_template('win.html', score=session.get('score', 0))


# Logout (optional but useful)
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


# Run app
if __name__ == '__main__':
    app.run(debug=True)