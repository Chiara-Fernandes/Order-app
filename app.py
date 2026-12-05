
import streamlit as st
import os

# --------------------------------
# CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Sushi House",
    page_icon="🍣",
    layout="wide"
)

# --------------------------------
# DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #111111;
    color: white;
}

header[data-testid="stHeader"] {
    background: #111111;
}

h1, h2, h3 {
    font-family: Georgia, serif;
    color: white !important;
}

.hero {
    background: linear-gradient(90deg, #171010, #38201c);
    padding: 45px 35px;
    border-radius: 15px;
    margin-bottom: 30px;
    border: 1px solid #49302b;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 10px;
}

.hero span {
    color: #ed2938;
}

.hero p {
    color: #dddddd;
    font-size: 18px;
}

.product-card {
    background: #222222;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #383838;
    margin-bottom: 10px;
}

.product-card h3 {
    font-size: 21px;
}

.product-card p {
    color: #bbbbbb;
    font-size: 14px;
}

.price {
    color: #ed2938;
    font-size: 22px;
    font-weight: bold;
}

.cart-box {
    background: #202020;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #444444;
}

hr {
    border-color: #444444;
}

.stButton button {
    background-color: #c51e2a;
    color: white;
    border: none;
    border-radius: 7px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #ed2938;
    color: white;
}

footer {
    text-align: center;
    color: #888888;
    padding: 30px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# CATALOGUE
# --------------------------------

products = [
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


# --------------------------------
# INITIALISATION DU PANIER
# --------------------------------

if "cart" not in st.session_state:
    st.session_state.cart = {}

cart = st.session_state.cart


# --------------------------------
# FONCTIONS
# --------------------------------

def add_to_cart(product_id):
    cart[product_id] = cart.get(product_id, 0) + 1


def remove_from_cart(product_id):
    if product_id in cart:
        del cart[product_id]


def change_quantity(product_id, amount):
    new_quantity = cart.get(product_id, 0) + amount

    if new_quantity <= 0:
        remove_from_cart(product_id)
    else:
        cart[product_id] = new_quantity


def calculate_total():
    total = 0

    for product in products:
        quantity = cart.get(product["id"], 0)
        total += product["price"] * quantity

    return total


# --------------------------------
# HEADER
# --------------------------------

st.markdown("""
<div style="display:flex; justify-content:space-between;
align-items:center; padding:10px 0 25px 0;">

<div>
<h1 style="margin:0;">🍣 SUSHI <span style="color:#ed2938">HOUSE</span></h1>
<p style="color:#aaaaaa;">Japanese Food Experience</p>
</div>

<div style="color:#ed2938;font-weight:bold;">
FRESH JAPANESE CUISINE
</div>

</div>
""", unsafe_allow_html=True)


# --------------------------------
# HERO
# --------------------------------

st.markdown("""
<div class="hero">
<h1>Fresh Sushi,<br><span>Made With Love.</span></h1>
<p>Discover authentic Japanese flavours.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# PAGE LAYOUT
# --------------------------------

menu_column, cart_column = st.columns([2.4, 1])


# --------------------------------
# MENU
# --------------------------------

with menu_column:

    st.markdown("## Our Menu")

    for start in range(0, len(products), 3):

        product_columns = st.columns(3)

        for column, product in zip(
            product_columns,
            products[start:start + 3]
        ):

            with column:

                st.image(
                    product["image"],
                    use_container_width=True
                )

                st.markdown(
                    f"""
                    <div class="product-card">
                    <h3>{product['name']}</h3>
                    <p>{product['description']}</p>
                    <p><b>Ingredients:</b> {product['ingredients']}</p>
                    <div class="price">{product['price']:.2f} €</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "＋ Add to cart",
                    key=f"add_{product['id']}",
                    use_container_width=True
                ):
                    add_to_cart(product["id"])
                    st.rerun()


# --------------------------------
# SHOPPING CART
# --------------------------------

with cart_column:

    st.markdown("## 🛒 Your Cart")

    st.markdown('<div class="cart-box">', unsafe_allow_html=True)

    if not cart:

        st.info("Your cart is empty. Add some delicious sushi!")

    else:

        for product in products:

            product_id = product["id"]
            quantity = cart.get(product_id, 0)

            if quantity > 0:

                st.markdown(f"**{product['name']}**")

                st.caption(
                    f"{product['price']:.2f} € x {quantity}"
                )

                quantity_columns = st.columns([1, 1, 1, 1])

                with quantity_columns[0]:
                    if st.button("−", key=f"minus_{product_id}"):
                        change_quantity(product_id, -1)
                        st.rerun()

                with quantity_columns[1]:
                    st.write(f"**{quantity}**")

                with quantity_columns[2]:
                    if st.button("+", key=f"plus_{product_id}"):
                        change_quantity(product_id, 1)
                        st.rerun()

                with quantity_columns[3]:
                    if st.button("🗑️", key=f"delete_{product_id}"):
                        remove_from_cart(product_id)
                        st.rerun()

                subtotal = product["price"] * quantity

                st.caption(f"Subtotal: {subtotal:.2f} €")
                st.divider()

    total = calculate_total()

    st.markdown(
        f"""
        <h2 style="display:flex;justify-content:space-between;">
        Total: <span style="color:#ed2938;">{total:.2f} €</span>
        </h2>
        """,
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


    # --------------------------------
    # STRIPE PAYMENT
    # --------------------------------

    st.markdown("### 💳 Payment")

    if st.button(
        "Proceed to payment →",
        use_container_width=True,
        disabled=not cart
    ):

        stripe_key = os.environ.get("STRIPE_SECRET_KEY")

        try:
            stripe_key = st.secrets.get(
                "STRIPE_SECRET_KEY",
                stripe_key
            )
        except Exception:
            pass

        if not stripe_key:

            st.warning(
                "Stripe is not configured yet. "
                "Please add your Stripe test key in Streamlit Secrets."
            )

        else:

            try:
                import stripe

                stripe.api_key = stripe_key

                line_items = []

                for product in products:

                    quantity = cart.get(product["id"], 0)

                    if quantity > 0:

                        line_items.append({
                            "price_data": {
                                "currency": "eur",
                                "product_data": {
                                    "name": product["name"]
                                },
                                "unit_amount": int(
                                    round(product["price"] * 100)
                                )
                            },
                            "quantity": quantity
                        })

                app_url = os.environ.get(
                    "APP_URL",
                    "http://localhost:8501"
                )

                try:
                    app_url = st.secrets.get("APP_URL", app_url)
                except Exception:
                    pass

                checkout_session = stripe.checkout.Session.create(
                    payment_method_types=["card"],
                    line_items=line_items,
                    mode="payment",
                    success_url=app_url + "/?payment=success",
                    cancel_url=app_url
                )

                st.link_button(
                    "Open secure Stripe checkout",
                    checkout_session.url,
                    use_container_width=True
                )

            except Exception as error:
                st.error(f"Payment error: {error}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.markdown("""
<div style="text-align:center;padding:20px;color:#999999;">
<h3>🍣 SUSHI HOUSE</h3>
<p>Fresh Japanese cuisine, made with passion.</p>
<p>© 2026 Sushi House</p>
</div>
""", unsafe_allow_html=True)
