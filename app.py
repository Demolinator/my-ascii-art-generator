from flask import Flask, render_template, request
import pyfiglet

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form['text']
        font = request.form['font']
        ascii_art = pyfiglet.figlet_format(text, font=font)
        return render_template('index.html', ascii_art=ascii_art)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
