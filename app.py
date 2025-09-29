from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory car listings (for demo)
cars = [
    {'make': 'Toyota', 'model': 'Camry', 'year': '2020', 'price': '20000'},
    {'make': 'Honda', 'model': 'Civic', 'year': '2019', 'price': '18000'},
    {'make': 'Ford', 'model': 'Mustang', 'year': '2021', 'price': '30000'}
]

@app.route('/')
def index():
    return render_template('index.html', cars=cars)

@app.route('/add', methods=['GET', 'POST'])
def add_car():
    if request.method == 'POST':
        car = {
            'make': request.form['make'],
            'model': request.form['model'],
            'year': request.form['year'],
            'price': request.form['price']
        }
        cars.append(car)
        return redirect(url_for('index'))
    return render_template('add_car.html')

if __name__ == '__main__':
    app.run(debug=True)
