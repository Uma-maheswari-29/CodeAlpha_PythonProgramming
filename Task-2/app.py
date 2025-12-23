from flask import Flask, request, render_template_string

app = Flask(__name__)

# Hardcoded stock prices (all keys in lowercase)
STOCK_PRICES = {
    "apple": 180,
    "banana": 50,
    "custard apple": 140,
    "onion": 70,
    "chilly": 45,
    "cabbage": 30,
    "dragon": 90,
    "kiwi": 100,
    "spinach": 20,
    "tomato": 40,
    "potato": 45,
    "papaya": 60,
    "coconut": 50
}

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Stock Portfolio Tracker</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 40px; }
        input { padding: 5px; margin: 5px; }
        button { padding: 6px 12px; }
        table { margin: auto; border-collapse: collapse; }
        th, td { padding: 8px 12px; border: 1px solid black; }
    </style>
</head>
<body>

<h1>Stock Portfolio Tracker</h1>

<form method="post">
    <input type="text" name="stock" placeholder="Stock Name" required>
    <input type="number" name="quantity" placeholder="Quantity" min="1" required>
    <button type="submit">Add Stock</button>
</form>

{% if error %}
<p style="color:red;">{{ error }}</p>
{% endif %}

{% if portfolio %}
<h2>Portfolio</h2>
<table>
    <tr>
        <th>Stock</th>
        <th>Quantity</th>
        <th>Price</th>
        <th>Total</th>
    </tr>
    {% for item in portfolio %}
    <tr>
        <td>{{ item.stock }}</td>
        <td>{{ item.qty }}</td>
        <td>${{ item.price }}</td>
        <td>${{ item.total }}</td>
    </tr>
    {% endfor %}
</table>

<h3>Total Investment Value: ${{ grand_total }}</h3>
{% endif %}

</body>
</html>
"""

portfolio = []

@app.route("/", methods=["GET", "POST"])
def index():
    global portfolio
    error = None

    if request.method == "POST":
        stock_input = request.form["stock"].strip().lower()
        qty = int(request.form["quantity"])

        if stock_input in STOCK_PRICES:
            price = STOCK_PRICES[stock_input]
            total = price * qty

            portfolio.append({
                "stock": stock_input.title(),  # Display nicely
                "qty": qty,
                "price": price,
                "total": total
            })

            # Optional: save to file
            with open("portfolio.txt", "a") as f:
                f.write(f"{stock_input.title()}, {qty}, ${total}\n")
        else:
            error = "Stock not found in price list."

    grand_total = sum(item["total"] for item in portfolio)

    return render_template_string(
        HTML,
        portfolio=portfolio,
        grand_total=grand_total,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
