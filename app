
from flask import Flask, render_template_string, request, redirect, url_for, session
import stripe
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret")

stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "")

# CATALOGUE DES PRODUITS
PRODUCTS = [
    {
        "id": 1,
        "name": "Salmon Maki",
        "description": "Fresh salmon wrapped in sushi rice and seaweed.",
        "ingredients": "Salmon, sushi rice, nori, rice vinegar",
        "price": 6.50,
        "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
    },
    {
        "id": 2,
        "name": "California Roll",
        "description": "A delicious combination of crab, avocado and cucumber.",
        "ingredients": "Crab, avocado, cucumber, rice, sesame",
        "price": 8.90,
        "image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
    },
    {
        "id": 3,
        "name": "Salmon Nigiri",
        "description": "Fresh salmon slices served over seasoned rice.",
        "ingredients": "Salmon, sushi rice",
        "price": 7.50,
        "image": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"
    },
    {
        "id": 4,
        "name": "Dragon Roll",
        "description": "A signature roll with avocado and fresh ingredients.",
        "ingredients": "Shrimp, avocado, cucumber, rice, nori",
        "price": 12.90,
        "image": "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"
    },
    {
        "id": 5,
        "name": "Tuna Sashimi",
        "description": "Fresh slices of premium tuna.",
        "ingredients": "Fresh tuna",
        "price": 10.50,
        "image": "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"
    },
    {
        "id": 6,
        "name": "Maki Avocado",
        "description": "A fresh and creamy vegetarian maki.",
        "ingredients": "Avocado, sushi rice, nori",
        "price": 5.90,
        "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"
    }
]


# PAGE PRINCIPALE
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SUSHI HOUSE</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    background: #faf8f5;
    color: #222;
}

header {
    background: #171717;
    color: white;
    padding: 25px 8%;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-size: 25px;
    font-weight: bold;
    letter-spacing: 3px;
}

.hero {
    padding: 90px 8%;
    background: #29231f;
    color: white;
    text-align: center;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 15px;
}

.hero p {
    color: #ddd;
    font-size: 18px;
}

.container {
    padding: 55px 8%;
}

.container h2 {
    margin-bottom: 30px;
    font-size: 30px;
}

.products {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 25px;
}

.card {
    background: white;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 15px #00000010;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
}

.card img {
    width: 100%;
    height: 200px;
    object-fit: cover;
}

.card-content {
    padding: 20px;
}

.card h3 {
    margin-bottom: 10px;
}

.description {
    color: #666;
    font-size: 14px;
    margin-bottom: 10px;
}

.ingredients {
    font-size: 12px;
    color: #999;
    margin-bottom: 15px;
}

.price {
    font-weight: bold;
    font-size: 20px;
    margin-bottom: 15px;
}

button {
    background: #b33b2e;
    color: white;
    border: none;
    padding: 12px 18px;
    border-radius: 6px;
    cursor: pointer;
    transition: 0.2s;
}

button:hover {
    background: #862a21;
}

.cart {
    background: white;
    padding: 25px;
    border-radius: 12px;
    margin-top: 50px;
    box-shadow: 0 4px 15px #00000010;
}

.cart h2 {
    margin-bottom: 20px;
}

.cart-item {
    display: flex;
    justify-content: space-between;
    padding: 12px 0;
    border-bottom: 1px solid #eee;
    gap: 10px;
}

.total {
    font-size: 24px;
    font-weight: bold;
    margin: 25px 0;
    text-align: right;
}

.checkout {
    display: block;
    margin-left: auto;
    font-size: 16px;
}

footer {
    background: #171717;
    color: white;
    text-align: center;
    padding: 30px;
    margin-top: 60px;
}

@media(max-width:600px) {
    .hero h1 { font-size: 34px; }
    header { padding: 20px; }
    .container { padding: 35px 5%; }
}
</style>
</head>

<body>

<header>
    <div class="logo">SUSHI HOUSE</div>
    <div>Japanese Food Experience</div>
</header>

<section class="hero">
    <h1>Fresh Sushi, Made With Love.</h1>
    <p>Discover authentic Japanese flavours.</p>
</section>

<section class="container">
    <h2>Our Menu</h2>

    <div class="products">
    {% for product in products %}
        <div class="card">
            <img src="{{ product.image }}" alt="{{ product.name }}">
            <div class="card-content">
                <h3>{{ product.name }}</h3>
                <p class="description">{{ product.description }}</p>
                <p class="ingredients">
                    Ingredients: {{ product.ingredients }}
                </p>
                <p class="price">{{ "%.2f"|format(product.price) }} €</p>
                <button onclick="addToCart({{ product.id }})">
                    Add to cart
                </button>
            </div>
        </div>
    {% endfor %}
    </div>

    <div class="cart">
        <h2>Your Shopping Cart</h2>
        <div id="cart-items">Your cart is empty.</div>
        <div class="total">
            Total: <span id="total">0.00</span> €
        </div>

        <button class="checkout" onclick="checkout()">
            Proceed to payment
        </button>
    </div>
</section>

<footer>
    SUSHI HOUSE © 2026 - Fresh Japanese Cuisine
</footer>

<script>
const products = {{ products | tojson }};
let cart = {};

function addToCart(id) {
    cart[id] = (cart[id] || 0) + 1;
    updateCart();
}

function removeFromCart(id) {
    delete cart[id];
    updateCart();
}

function changeQuantity(id, amount) {
    cart[id] = (cart[id] || 0) + amount;

    if (cart[id] <= 0) {
        delete cart[id];
    }

    updateCart();
}

function updateCart() {
    const cartItems = document.getElementById("cart-items");
    const totalElement = document.getElementById("total");

    cartItems.innerHTML = "";
    let total = 0;

    if (Object.keys(cart).length === 0) {
        cartItems.innerHTML = "Your cart is empty.";
    }

    for (const id in cart) {
        const product = products.find(p => p.id == id);
        const quantity = cart[id];
        const subtotal = product.price * quantity;

        total += subtotal;

        cartItems.innerHTML += `
            <div class="cart-item">
                <div>
                    <strong>${product.name}</strong><br>
                    ${quantity} x ${product.price.toFixed(2)} €
                </div>
                <div>
                    ${subtotal.toFixed(2)} €
                    <button onclick="changeQuantity(${id}, -1)">−</button>
                    <button onclick="changeQuantity(${id}, 1)">+</button>
                    <button onclick="removeFromCart(${id})">Remove</button>
                </div>
            </div>
        `;
    }

    totalElement.textContent = total.toFixed(2);
}

async function checkout() {
    if (Object.keys(cart).length === 0) {
        alert("Your cart is empty!");
        return;
    }

    const response = await fetch("/create-checkout-session", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({cart: cart})
    });

    const data = await response.json();

    if (data.url) {
        window.location.href = data.url;
    } else {
        alert(data.error || "Payment error.");
    }
}

updateCart();
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, products=PRODUCTS)


# PAIEMENT STRIPE
@app.route("/create-checkout-session", methods=["POST"])
def create_checkout_session():

    if not stripe.api_key:
        return {"error": "Stripe API key is not configured."}, 503

    data = request.get_json()
    cart = data.get("cart", {})

    line_items = []

    try:
        for product_id, quantity in cart.items():

            product = next(
                (p for p in PRODUCTS if str(p["id"]) == str(product_id)),
                None
            )

            quantity = int(quantity)

            if product is None or quantity < 1 or quantity > 50:
                return {"error": "Invalid cart."}, 400

            line_items.append({
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": product["name"]
                    },
                    "unit_amount": int(round(product["price"] * 100))
                },
                "quantity": quantity
            })

        if not line_items:
            return {"error": "Your cart is empty."}, 400

        checkout_session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=line_items,
            mode="payment",
            success_url=url_for("success", _external=True),
            cancel_url=url_for("home", _external=True)
        )

        return {"url": checkout_session.url}

    except stripe.error.StripeError:
        return {"error": "Unable to create payment session."}, 502


@app.route("/success")
def success():
    return """
    <h1>Thank you for your order!</h1>
    <p>Your payment has been submitted.</p>
    <a href="/">Back to menu</a>
    """


if __name__ == "__main__":
    app.run(debug=True)
