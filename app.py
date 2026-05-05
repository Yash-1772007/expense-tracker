from flask import Flask, render_template, request

app = Flask(__name__)

expenses = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        amount = request.form['amount']
        category = request.form['category']
        expenses.append({'amount': float(amount), 'category': category})
    
    return render_template('index.html', expenses=expenses)

@app.route('/analyze')
def analyze():
    total = sum(e['amount'] for e in expenses)

    categories = {}
    for e in expenses:
        categories[e['category']] = categories.get(e['category'], 0) + e['amount']

    # 🔥 ADD THIS PART HERE
    max_cat = max(categories, key=categories.get) if categories else "None"
    insight = f"You are spending most on {max_cat}. Try to reduce it!"

    # 🔥 MODIFY RETURN
    return render_template(
        'analysis.html',
        total=total,
        categories=categories,
        insight=insight
    )

if __name__ == '__main__':
    app.run(debug=True)