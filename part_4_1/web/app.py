from flask import Flask, render_template, request, redirect
import logging

app = Flask(__name__)

# Configure logging to a file for user interactions 
logging.basicConfig(
    filename='interactions.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    # Logging the interaction 
    logging.info(f"LOGIN ATTEMPT: User={username}")
    print(f"Logged login for {username}")
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)