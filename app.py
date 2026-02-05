from flask import Flask, render_template

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ekkir-fundacja-2015-secret-key'

@app.route('/')
def index():
    """Strona główna - O nas"""
    return render_template('index.html')

@app.route('/wspolpraca')
def wspolpraca():
    """Współpraca"""
    return render_template('wspolpraca.html')

@app.route('/wydarzenia')
def wydarzenia():
    """Wydarzenia zrealizowane"""
    return render_template('wydarzenia.html')

@app.route('/zespoly')
def zespoly():
    """Zespoły"""
    return render_template('zespoly.html')

@app.route('/eksperci')
def eksperci():
    """Nasi Eksperci"""
    return render_template('eksperci.html')

@app.route('/publikacje')
def publikacje():
    """Publikacje"""
    return render_template('publikacje.html')

@app.route('/kontakt')
def kontakt():
    """Kontakt"""
    return render_template('kontakt.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
