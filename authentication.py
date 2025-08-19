from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Required for session and flash messages

# Dummy dictionary to store user data
users = {
    'testuser': {
        'username': 'testuser',
        'email': 'testuser@example.com',
        'password': 'Test1234'
    }
}

def validate_password(password):
    # Password should be alphanumeric and at least 8 characters long
    if len(password) < 8 or not any(char.isalpha() for char in password) or not any(char.isdigit() for char in password):
        return False
    return True

@app.route('/')
def intro():
    return render_template('intro.html')

@app.route('/login')
def index():
    return render_template('login.html')
@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/signup', methods=['POST'])
def signup():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    confirm_password = request.form['confirm_password']

    # Check if username already exists
    if username in users:
        flash('Username already taken!', 'error')
        return redirect(url_for('index'))

    # Check if passwords match
    if password != confirm_password:
        flash('Passwords do not match!', 'error')
        return redirect(url_for('index'))

    # Validate password
    if not validate_password(password):
        flash('Password must be at least 8 characters long and contain both letters and numbers.', 'error')
        return redirect(url_for('index'))

    # Add user to the dictionary
    users[username] = {
        'username': username,
        'email': email,
        'password': password
    }
    flash('Sign-up successful! Please sign in.', 'success')
    return redirect(url_for('index'))

@app.route('/signin', methods=['POST'])
def signin():
    username = request.form['username']
    password = request.form['password']

    # Check if username exists
    if username not in users:
        flash('Username does not exist!', 'error')
        return redirect(url_for('index'))

    # Check if the password matches
    if users[username]['password'] != password:
        flash('Incorrect password!', 'error')
        return redirect(url_for('index'))

    flash(f'Welcome, {username}!', 'success')
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
