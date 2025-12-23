from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    info = {
        'title': 'Flask Application',
        'message': 'Welcome to my Flask app!',
        'current_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'list_items': [
            {'name': 'Python', 'description': 'Programming language'},
            {'name': 'Flask', 'description': 'Web framework'},
            {'name': 'HTML', 'description': 'Markup language'}
        ]
    }
    return render_template('index.html', info=info)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
