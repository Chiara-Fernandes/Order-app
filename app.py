
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sushi House | Japanese Food Experience</title>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    background: #111;
    color: white;
    font-family: Arial, sans-serif;
}

header {
    height: 85px;
    background: #090909;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 6%;
    border-bottom: 1px solid #333;
    position: sticky;
    top: 0;
    z-index: 10;
}

.logo {
    font-family: Georgia, serif;
    font-size: 27px;
    font-weight: bold;
    letter-spacing: 2px;
}

.logo span { color: #e52b38; }

nav { display: flex; gap: 30px; }

nav a {
    color: white;
    text-decoration: none;
    cursor: pointer;
}

.cart-button {
    background: #c51e2a;
    color: white;
    padding: 12px 20px;
    border-radius: 8px;
    cursor: pointer;
    border: 0;
}

.hero {
    min-height: 320px;
    padding: 75px 8%;
    background:
      linear-gradient(90deg, #100b0b 10%, #100b0b99 55%, transparent),
      url('https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=1600')
      center 48% / cover;
}

.hero h1 {
    font-family: Georgia, serif;
    font-size: clamp(36px, 6vw, 65px);
    max-width: 650px;
    line-height: 1.1;
}

.hero h1 span { color: #ed2938; }

.hero p {
    margin: 18px 0;
    font-size: 18px;
    color: #ddd;
}

.primary {
    background: #c51e2a;
    color: white;
    border: 0;
    padding: 14px 25px;
    border-radius: 8px;
    font-weight: bold;
    cursor: pointer;
}

.layout {
    display: grid;
    grid-template-columns: 1fr 340px;
    gap: 25px;
    padding: 35px 5%;
    align-items: start;
}

.section-title {
    font-family: Georgia, serif;
    font-size: 35px;
    text-align: center;
    margin-bottom: 25px;
}

.products {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}

.product {
    background: #222;
    border: 1px solid #333;
    border-radius: 15px;
    overflow: hidden;
    transition: .25s;
}

.product:hover { transform: translateY(-5px); }

.product img {
    width: 100%;
    height: 165px;
    object-fit: cover;
}

.product-content { padding: 14px; }

.product h3 {
    font-family: Georgia, serif;
    font-size: 20px;
    margin-bottom: 8px;
}

.description, .ingredients {
    color: #bbb;
    font-size: 13px;
    line-height: 1.5;
    margin-bottom: 10px;
}

.product-bottom {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 5px;
}

.price {
    color: white;
    font-size: 19px;
    font-weight: bold;
}

.add {
    background: #c51e2a;
    border: none;
    color: white;
    border-radius: 7px;
    padding: 10px 12px;
    cursor: pointer;
    font-weight: bold;
}

.add:hover, .primary:hover, .cart-button:hover {
    background: #ed2938;
}

.cart {
    background: #1c1c1c;
    border: 1px solid #333;
    border-radius: 15px;
    padding: 22px;
    position: sticky;
    top: 105px;
}

.cart h2 {
    font-family: Georgia, serif;
    font-size: 27px;
    margin-bottom: 20px;
}

.cart-item {
    padding: 15px 0;
    border-bottom: 1px solid #393939;
}

.cart-info {
    display: flex;
    justify-content: space-between;
    gap: 8px;
}

.cart-info strong { font-size: 14px; }

.cart-controls {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 12px;
}

.cart-controls button {
    background: #393939;
    color: white;
    border: 0;
    border-radius: 5px;
    padding: 6px 12px;
    cursor: pointer;
}

.remove {
    margin-left: auto;
    color: #ed2938 !important;
}

.total {
    display: flex;
    justify-content: space-between;
    margin: 22px 0;
    font-size: 22px;
    font-weight: bold;
}

.total span { color: #ed2938; }

.checkout {
    width: 100%;
    background: #c51e2a;
    border: 0;
    color: white;
    padding: 15px;
    font-size: 15px;
    border-radius: 8px;
    font-weight: bold;
    cursor: pointer;
}

.empty {
    color: #aaa;
    padding: 15px 0;
}

footer {
    background: #080808;
    text-align: center;
    padding: 30px;
    color: #aaa;
    margin-top: 40px;
}

@media(max-width: 1000px) {
    .layout { grid-template-columns: 1fr; }
    .cart { position: static; }
}

@media(max-width: 650px) {
    .products { grid-template-columns: repeat(2, 1fr); }
    nav { display: none; }
    .hero { padding: 55px 7%; }
}

@media(max-width: 430px) {
    .products { grid-template-columns: 1fr; }
}
</style>
</head>

<body>

<header>
    <div class="logo">SUSHI <span>HOUSE</span></div>
    <nav>
        <a href="#menu">Menu</a>
        <a href="#about">About</a>
        <a href="#contact">Contact</a>
    </nav>
    <button class="cart-button" onclick="document.getElementById('cart').scrollIntoView({behavior:'smooth'})">
        🛒 Cart (<span id="count">0</span>)
    </button>
</header>

<section class="hero">
    <h1>Fresh Sushi,<br><span>Made With Love.</span></h1>
    <p>Discover authentic Japanese flavours.</p>
    <button class="primary" onclick="document.getElementById('menu').scrollIntoView({behavior:'smooth'})">
        Order Now →
    </button>
</section>

<main class="layout">

<section id="menu">
    <h2 class="section-title">Our Menu</h2>
    <div class="products" id="products"></div>
</section>

<aside class="cart" id="cart">
    <h2>🛒 Your Cart</h2>
    <div id="cart-items"></div>

    <div class="total">
        <span>Total:</span>
        <span id="total">0.00 €</span>
    </div>

    <button class="checkout" onclick="checkout()">
        Proceed to payment →
    </button>
    <p style="text-align:center;color:#aaa;font-size:12px;margin-top:15px">
        🔒 Secure online checkout
    </p>
</aside>

</main>

<footer id="about">
    <h3>SUSHI HOUSE</h3>
    <p>Fresh Japanese cuisine, made with passion.</p>
    <p id="contact">© 2026 Sushi House</p>
</footer>

<script>
const products = [
{
id:1, name:"Salmon Maki",
description:"Fresh salmon wrapped in sushi rice and seaweed.",
ingredients:"Salmon, sushi rice, nori, rice vinegar",
price:6.50,
image:"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
},
{
id:2, name:"California Roll",
description:"A delicious combination of crab, avocado and cucumber.",
ingredients:"Crab, avocado, cucumber, rice, sesame",
price:8.90,
image:"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},
{
id:3, name:"Salmon Nigiri",
description:"Fresh salmon slices served over seasoned rice.",
ingredients:"Salmon, sushi rice",
price:7.50,
image:"https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"
},
{
id:4, name:"Dragon Roll",
description:"A signature roll with avocado and fresh ingredients.",
ingredients:"Shrimp, avocado, cucumber, rice, nori",
price:12.90,
image:"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"
},
{
id:5, name:"Tuna Sashimi",
description:"Fresh slices of premium tuna.",
ingredients:"Fresh tuna",
price:10.50,
image:"https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"
},
{
id:6, name:"Maki Avocado",
description:"A fresh and creamy vegetarian maki.",
ingredients:"Avocado, sushi rice, nori",
price:5.90,
image:"https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"
}
];

let cart = {};

function displayProducts() {
    document.getElementById("products").innerHTML =
    products.map(p => `
        <article class="product">
            <img src="${p.image}" alt="${p.name}" loading="lazy">
            <div class="product-content">
                <h3>${p.name}</h3>
                <p class="description">${p.description}</p>
                <p class="ingredients">Ingredients: ${p.ingredients}</p>
                <div class="product-bottom">
                    <span class="price">${p.price.toFixed(2)} €</span>
                    <button class="add" onclick="addToCart(${p.id})">
                        Add to cart
                    </button>
                </div>
            </div>
        </article>
    `).join("");
}

function addToCart(id) {
    cart[id] = (cart[id] || 0) + 1;
    updateCart();
}

function changeQuantity(id, amount) {
    cart[id] += amount;
    if(cart[id] <= 0) delete cart[id];
    updateCart();
}

function removeItem(id) {
    delete cart[id];
    updateCart();
}

function updateCart() {
    const container = document.getElementById("cart-items");
    const ids = Object.keys(cart);

    if(ids.length === 0) {
        container.innerHTML = '<p class="empty">Your cart is empty.</p>';
    } else {
        container.innerHTML = ids.map(id => {
            const p = products.find(item => item.id == id);
            const quantity = cart[id];

            return `
            <div class="cart-item">
                <div class="cart-info">
                    <strong>${p.name}</strong>
                    <strong>${(p.price * quantity).toFixed(2)} €</strong>
                </div>
                <div class="cart-controls">
                    <button onclick="changeQuantity(${id},-1)">−</button>
                    <span>${quantity}</span>
                    <button onclick="changeQuantity(${id},1)">+</button>
                    <button class="remove" onclick="removeItem(${id})">✕</button>
                </div>
            </div>`;
        }).join("");
    }

    const total = ids.reduce((sum,id) => {
        const p = products.find(item => item.id == id);
        return sum + p.price * cart[id];
    }, 0);

    const count = ids.reduce((sum,id) => sum + cart[id], 0);

    document.getElementById("total").textContent = total.toFixed(2) + " €";
    document.getElementById("count").textContent = count;
}

function checkout() {
    if(Object.keys(cart).length === 0) {
        alert("Your cart is empty!");
        return;
    }

    const order = products
        .filter(p => cart[p.id])
        .map(p => `${p.name} x ${cart[p.id]} = ${(p.price * cart[p.id]).toFixed(2)} €`)
        .join("\n");

    const total = products.reduce((sum,p) =>
        sum + p.price * (cart[p.id] || 0), 0
    );

    alert(
        "YOUR ORDER\n\n" + order +
        "\n\nTOTAL: " + total.toFixed(2) + " €" +
        "\n\nOnline payment will be available once Stripe is connected."
    );
}

displayProducts();
updateCart();
</script>

</body>
</html>
