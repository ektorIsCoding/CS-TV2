from flask import Flask, render_template, request, redirect
import logging

app = Flask(__name__)

# Same logging setup as Part 4.1
logging.basicConfig(filename='interactions.log', level=logging.INFO)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    logging.info(f"SECURE LOGIN ATTEMPT: User={username}")
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, ssl_context=('fullchain.crt', 'server.key'))
    # app.run(host='0.0.0.0', port=5000) # Plain HTTP for the capture