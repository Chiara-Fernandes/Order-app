
import streamlit as st
import os

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sakura Sushi | Japanese Restaurant",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# STYLE JAPONAIS MINIMALISTE
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background: #FAF9F6;
    color: #292929;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #292929 !important;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

.hero {
    background:
    linear-gradient(90deg, rgba(255,255,255,.95) 5%,
    rgba(255,255,255,.65) 55%, rgba(255,255,255,.05)),
    url('https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600')
    center 48% / cover;
    border-radius: 18px;
    padding: 65px 55px;
    min-height: 280px;
    margin: 15px 0 35px 0;
    border: 1px solid #eee6e2;
}

.hero h1 {
    font-size: 48px;
    line-height: 1.2;
}

.hero p {
    font-size: 17px;
    color: #625b58;
}

.sakura {
    color: #A52A35;
}

.product-card {
    background: #FFFFFF;
    border: 1px solid #EEEAE5;
    border-radius: 14px;
    padding: 13px;
    min-height: 180px;
}

.product-name {
    font-family: 'Playfair Display', serif;
    font-size: 20px;
    font-weight: 600;
    margin: 8px 0;
    color: #292929;
}

.product-description {
    font-size: 13px;
    color: #77716D;
    min-height: 38px;
}

.product-price {
    color: #A52A35;
    font-weight: 700;
    font-size: 19px;
    margin-top: 10px;
}

.category-title {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    margin: 25px 0;
}

.cart-card {
    background: white;
    border: 1px solid #eee6e2;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.total-box {
    background: #F5E9E8;
    border-radius: 12px;
    padding: 20px;
    margin-top: 20px;
}

.stButton button {
    background: #A52A35;
    color: white;
    border: none;
    border-radius: 8px;
    min-height: 40px;
    font-weight: 600;
}

.stButton button:hover {
    background: #81212A;
    color: white;
    border: none;
}

.stButton button:disabled {
    background: #D8D0CD;
    color: #777;
}

.stRadio > div {
    gap: 10px;
}

.stRadio label {
    color: #292929 !important;
}

div[data-baseweb="select"] > div {
    background: white;
    border-color: #E8DFDA;
    border-radius: 8px;
}

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: #E9E2DC;
}

footer {
    visibility: hidden;
}

@media(max-width: 700px) {
    .hero {
        padding: 35px 20px;
        min-height: 220px;
    }
    .hero h1 {
        font-size: 34px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# CATALOGUE
# ==========================================

products = [

# NIGIRI
{"id":1,"name":"Salmon Nigiri","category":"Nigiri","description":"Fresh salmon over seasoned sushi rice.","ingredients":"Salmon, sushi rice","price":6.50,"image":"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
{"id":2,"name":"Tuna Nigiri","category":"Nigiri","description":"Delicate slices of fresh tuna.","ingredients":"Tuna, sushi rice","price":7.00,"image":"https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"},
{"id":3,"name":"Ebi Nigiri","category":"Nigiri","description":"Japanese shrimp served on sushi rice.","ingredients":"Shrimp, sushi rice","price":6.00,"image":"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
{"id":4,"name":"Unagi Nigiri","category":"Nigiri","description":"Grilled eel with sweet Japanese sauce.","ingredients":"Eel, rice, teriyaki sauce","price":7.50,"image":"https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"},

# MAKI
{"id":5,"name":"Salmon Maki","category":"Maki","description":"Classic salmon rolls wrapped in nori.","ingredients":"Salmon, rice, nori","price":6.50,"image":"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
{"id":6,"name":"Avocado Maki","category":"Maki","description":"Fresh and creamy vegetarian rolls.","ingredients":"Avocado, rice, nori","price":5.50,"image":"https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
{"id":7,"name":"Tuna Maki","category":"Maki","description":"Fresh tuna wrapped in seasoned rice.","ingredients":"Tuna, rice, nori","price":7.00,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"},
{"id":8,"name":"Cucumber Maki","category":"Maki","description":"Light and refreshing cucumber rolls.","ingredients":"Cucumber, rice, nori","price":4.90,"image":"https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},

# CALIFORNIA
{"id":9,"name":"California Crab","category":"California Rolls","description":"Our classic California roll.","ingredients":"Crab, avocado, cucumber, sesame","price":8.90,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"},
{"id":10,"name":"Salmon Avocado Roll","category":"California Rolls","description":"Salmon and creamy avocado combination.","ingredients":"Salmon, avocado, rice","price":9.50,"image":"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"},
{"id":11,"name":"Tempura Shrimp Roll","category":"California Rolls","description":"Crispy shrimp in a delicious sushi roll.","ingredients":"Shrimp tempura, avocado, rice","price":10.90,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"},

# SPECIAL ROLLS
{"id":12,"name":"Dragon Roll","category":"Special Rolls","description":"An elegant roll with avocado and shrimp.","ingredients":"Shrimp, avocado, cucumber, rice","price":12.90,"image":"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"},
{"id":13,"name":"Rainbow Roll","category":"Special Rolls","description":"A colourful combination of fresh fish.","ingredients":"Salmon, tuna, avocado, crab","price":13.90,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"},
{"id":14,"name":"Tiger Roll","category":"Special Rolls","description":"A signature roll with crispy shrimp.","ingredients":"Shrimp, salmon, avocado, sauce","price":12.50,"image":"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"},

# SASHIMI
{"id":15,"name":"Salmon Sashimi","category":"Sashimi","description":"Freshly sliced premium salmon.","ingredients":"Fresh salmon","price":11.50,"image":"https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"},
{"id":16,"name":"Tuna Sashimi","category":"Sashimi","description":"Delicate slices of fresh tuna.","ingredients":"Fresh tuna","price":12.50,"image":"https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"},

# STARTERS
{"id":17,"name":"Edamame","category":"Starters","description":"Steamed young soybeans with sea salt.","ingredients":"Soybeans, sea salt","price":4.50,"image":"https://images.unsplash.com/photo-1515543904379-3d757afe72e4?w=600"},
{"id":18,"name":"Gyoza","category":"Starters","description":"Japanese dumplings with a crispy base.","ingredients":"Chicken, vegetables, soy sauce","price":6.90,"image":"https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"},
{"id":19,"name":"Miso Soup","category":"Starters","description":"Traditional Japanese miso soup.","ingredients":"Miso, tofu, seaweed","price":3.90,"image":"https://images.unsplash.com/photo-1547592180-85f173990554?w=600"},

# DRINKS
{"id":20,"name":"Ramune","category":"Drinks","description":"The iconic Japanese fizzy drink.","ingredients":"Carbonated drink","price":3.50,"image":"https://images.unsplash.com/photo-1544145945-f90425340c7e?w=600"},
{"id":21,"name":"Matcha Latte","category":"Drinks","description":"Creamy Japanese green tea latte.","ingredients":"Matcha, milk","price":4.90,"image":"https://images.unsplash.com/photo-1515823064-d6e0c04616a7?w=600"},
{"id":22,"name":"Japanese Green Tea","category":"Drinks","description":"Traditional refreshing green tea.","ingredients":"Japanese green tea","price":3.00,"image":"https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"},
{"id":23,"name":"Coca-Cola","category":"Drinks","description":"A refreshing classic soft drink.","ingredients":"Carbonated soft drink","price":2.90,"image":"https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600"},

# DESSERTS
{"id":24,"name":"Mochi Ice Cream","category":"Desserts","description":"Soft Japanese rice cakes with ice cream.","ingredients":"Rice flour, ice cream","price":5.90,"image":"https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"},
{"id":25,"name":"Matcha Cheesecake","category":"Desserts","description":"A delicate cheesecake with matcha flavour.","ingredients":"Cream cheese, matcha, biscuit","price":6.50,"image":"https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600"},

# FORMULAS
{"id":26,"name":"Sakura Lunch","category":"Menus","description":"A perfect lunch for one.","ingredients":"8 salmon maki, 4 salmon nigiri, 1 drink","price":15.90,"image":"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
{"id":27,"name":"Sushi Lover","category":"Menus","description":"A generous selection for sushi lovers.","ingredients":"8 California rolls, 6 salmon nigiri, 6 maki","price":22.90,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"},
{"id":28,"name":"Sakura Premium","category":"Menus","description":"Our premium Japanese dining experience.","ingredients":"Dragon roll, 6 sashimi, 4 nigiri, 2 mochi","price":29.90,"image":"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"},
{"id":29,"name":"Duo Box","category":"Menus","description":"A sharing box for two people.","ingredients":"16 California rolls, 8 salmon maki, 4 nigiri","price":32.90,"image":"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"}
]


# ==========================================
# INITIALISATION
# ==========================================

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "page" not in st.session_state:
    st.session_state.page = "menu"


def add_to_cart(product_id):
    cart = st.session_state.cart
    cart[product_id] = cart.get(product_id, 0) + 1


def change_quantity(product_id, amount):
    cart = st.session_state.cart
    new_quantity = cart.get(product_id, 0) + amount

    if new_quantity <= 0:
        cart.pop(product_id, None)
    else:
        cart[product_id] = new_quantity


def calculate_total():
    return sum(
        p["price"] * st.session_state.cart.get(p["id"], 0)
        for p in products
    )


def get_product(product_id):
    return next(p for p in products if p["id"] == product_id)


# ==========================================
# NAVIGATION
# ==========================================

header_left, header_right = st.columns([2, 3])

with header_left:
    st.markdown("""
    <h1 style="font-size:32px;margin-bottom:0;">
    🌸 SAKURA <span style="color:#A52A35;">SUSHI</span>
    </h1>
    <p style="color:#888;margin-top:0;">Japanese food experience</p>
    """, unsafe_allow_html=True)

with header_right:
    nav1, nav2 = st.columns(2)

    with nav1:
        if st.button("🍣  OUR MENU", use_container_width=True):
            st.session_state.page = "menu"
            st.rerun()

    with nav2:
        cart_count = sum(st.session_state.cart.values())
        if st.button(
            f"🛒  MY CART ({cart_count})",
            use_container_width=True
        ):
            st.session_state.page = "cart"
            st.rerun()

st.divider()


# ==========================================
# MENU PAGE
# ==========================================

if st.session_state.page == "menu":

    st.markdown("""
    <div class="hero">
        <h1>Discover the art of<br>
        <span class="sakura">Japanese cuisine.</span></h1>
        <p>Fresh ingredients. Authentic flavours. A little taste of Japan.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Explore our menu")
    st.caption("Discover our selection of freshly prepared Japanese dishes.")

    categories = [
        "All products",
        "Nigiri",
        "Maki",
        "California Rolls",
        "Special Rolls",
        "Sashimi",
        "Starters",
        "Drinks",
        "Desserts",
        "Menus"
    ]

    selected_category = st.selectbox(
        "Choose a category",
        categories
    )

    filtered_products = products

    if selected_category != "All products":
        filtered_products = [
            p for p in products
            if p["category"] == selected_category
        ]

    st.markdown(
        f'<div class="category-title">{selected_category}</div>',
        unsafe_allow_html=True
    )

    # Product cards

    for start in range(0, len(filtered_products), 3):

        cols = st.columns(3)

        for col, product in zip(
            cols,
            filtered_products[start:start+3]
        ):

            with col:

                st.image(
                    product["image"],
                    use_container_width=True
                )

                st.markdown(
                    f"""
                    <div class="product-card">
                        <div style="font-size:11px;color:#A52A35;
                        text-transform:uppercase;letter-spacing:1px;">
                            {product['category']}
                        </div>
                        <div class="product-name">{product['name']}</div>
                        <div class="product-description">
                            {product['description']}
                        </div>
                        <div style="font-size:12px;color:#999;margin-top:8px;">
                            {product['ingredients']}
                        </div>
                        <div class="product-price">
                            {product['price']:.2f} €
                        </div>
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
                    st.toast(f"{product['name']} added to your cart!")
                    st.rerun()

    st.markdown("---")

    st.markdown("""
    <div style="text-align:center;padding:30px;">
        <h2>Made with love, inspired by Japan 🌸</h2>
        <p style="color:#888;">
        Discover our selection and enjoy a unique Japanese experience.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# CART PAGE
# ==========================================

elif st.session_state.page == "cart":

    st.markdown("# 🛒 Your shopping cart")
    st.caption("Review your selection before proceeding to checkout.")

    if not st.session_state.cart:

        st.info("Your cart is currently empty.")

        if st.button("← Back to menu"):
            st.session_state.page = "menu"
            st.rerun()

    else:

        for product_id in list(st.session_state.cart.keys()):

            product = get_product(product_id)
            quantity = st.session_state.cart[product_id]

            col_image, col_info, col_price = st.columns([1, 3, 1])

            with col_image:
                st.image(
                    product["image"],
                    use_container_width=True
                )

            with col_info:
                st.markdown(f"### {product['name']}")
                st.caption(product["description"])
                st.write(f"{product['price']:.2f} € per item")

                q1, q2, q3, q4 = st.columns([1, 1, 1, 2])

                with q1:
                    if st.button("−", key=f"minus_{product_id}"):
                        change_quantity(product_id, -1)
                        st.rerun()

                with q2:
                    st.write(f"**{quantity}**")

                with q3:
                    if st.button("+", key=f"plus_{product_id}"):
                        change_quantity(product_id, 1)
                        st.rerun()

                with q4:
                    if st.button("Remove", key=f"remove_{product_id}"):
                        st.session_state.cart.pop(product_id, None)
                        st.rerun()

            with col_price:
                st.markdown(
                    f"**{product['price'] * quantity:.2f} €**"
                )

            st.divider()

        total = calculate_total()

        st.markdown("""
        <h3>Order summary</h3>
        """, unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="total-box">
                <div style="display:flex;justify-content:space-between;">
                    <span>Subtotal</span>
                    <b>{total:.2f} €</b>
                </div>
                <div style="display:flex;justify-content:space-between;
                margin-top:15px;font-size:23px;color:#A52A35;">
                    <b>Total</b>
                    <b>{total:.2f} €</b>
                </div>
                <p style="color:#777;font-size:12px;margin-top:10px;">
                    Delivery fees, if applicable, are not included.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### Delivery information")

        with st.form("delivery_form"):

            customer_name = st.text_input("Full name")
            customer_email = st.text_input("Email address")
            customer_address = st.text_area("Delivery address")

            submitted = st.form_submit_button(
                "Continue to secure payment",
                use_container_width=True
            )

            if submitted:

                if not customer_name or not customer_email or not customer_address:
                    st.error("Please complete all delivery fields.")

                elif "@" not in customer_email:
                    st.error("Please enter a valid email address.")

                else:

                    try:
                        import stripe

                        stripe_key = st.secrets["STRIPE_SECRET_KEY"]
                        stripe.api_key = stripe_key

                        line_items = []

                        for product_id, quantity in st.session_state.cart.items():

                            product = get_product(product_id)

                            line_items.append({
                                "price_data": {
                                    "currency": "eur",
                                    "product_data": {
                                        "name": product["name"]
                                    },
                                    "unit_amount": round(
                                        product["price"] * 100
                                    )
                                },
                                "quantity": quantity
                            })

                        app_url = st.secrets.get(
                            "APP_URL",
                            "http://localhost:8501"
                        )

                        checkout = stripe.checkout.Session.create(
                            payment_method_types=["card"],
                            line_items=line_items,
                            mode="payment",
                            customer_email=customer_email,
                            metadata={
                                "customer_name": customer_name,
                                "delivery_address": customer_address
                            },
                            success_url=app_url + "/?payment=success",
                            cancel_url=app_url
                        )

                        st.link_button(
                            "Pay securely with Stripe",
                            checkout.url,
                            use_container_width=True
                        )

                    except Exception as error:
                        st.error(
                            "Payment could not be started. "
                            "Check your Stripe configuration. "
                            + str(error)
                        )

        if st.button("← Continue shopping"):
            st.session_state.page = "menu"
            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:25px;color:#888;">
    <h3>🌸 SAKURA SUSHI</h3>
    <p>Japanese cuisine • Fresh ingredients • Made with love</p>
    <p>© 2026 Sakura Sushi</p>
</div>
""", unsafe_allow_html=True)
