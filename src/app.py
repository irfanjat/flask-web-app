from flask import Flask, render_template, request, redirect, url_for, flash, Response
import json
import os
import time
from datetime import datetime

app = Flask(__name__, template_folder='../templates')
app.secret_key = 'irfan-coffee-secret-key-2024'

DATA_FILE = 'orders.json'

MENU = {
    'Espresso': 3.50,
    'Latte': 4.50,
    'Cappuccino': 4.00,
    'Mocha': 5.00,
    'Americano': 3.50,
    'Macchiato': 4.50,
    'Flat White': 4.75,
    'Cold Brew': 4.25,
    'Hot Chocolate': 4.00,
    'Tea': 2.50,
}

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([], f)


def load_orders():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)


def save_orders(orders):
    with open(DATA_FILE, 'w') as f:
        json.dump(orders, f, indent=2)


@app.route('/')
def index():
    return render_template('index.html', menu=MENU)


@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        customer = request.form.get('customer')
        items = request.form.getlist('items')
        if not customer or not items:
            flash('Please provide your name and select at least one item.', 'error')
            return redirect(url_for('order'))

        total = sum(MENU[item] for item in items)
        order_data = {
            'id': int(datetime.now().timestamp()),
            'customer': customer,
            'items': items,
            'total': round(total, 2),
            'status': 'pending',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        }
        orders = load_orders()
        orders.append(order_data)
        save_orders(orders)
        flash(f'Order placed! Total: ${total:.2f}', 'success')
        return redirect(url_for('orders'))
    return render_template('order.html', menu=MENU)


@app.route('/orders')
def orders():
    all_orders = load_orders()
    return render_template('orders.html', orders=reversed(all_orders))


@app.route('/complete/<int:order_id>')
def complete(order_id):
    orders = load_orders()
    for o in orders:
        if o['id'] == order_id:
            o['status'] = 'completed'
            break
    save_orders(orders)
    return redirect(url_for('orders'))


@app.route('/health')
def health():
    return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}


@app.route('/metrics')
def metrics():
    orders = load_orders()
    total = len(orders)
    pending = sum(1 for o in orders if o['status'] == 'pending')
    completed = sum(1 for o in orders if o['status'] == 'completed')
    return Response(
        f"# Coffee Shop Metrics\n"
        f"orders_total {total}\n"
        f"orders_pending {pending}\n"
        f"orders_completed {completed}\n"
        f"uptime_seconds {int(time.time() - start_time)}\n",
        mimetype='text/plain'
    )


start_time = time.time()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
