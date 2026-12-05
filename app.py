
import streamlit as st
import stripe

st.set_page_config(
    page_title="Sakura Sushi",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background: #FAF9F6;
    color: #292522;
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #292522;
}

.hero {
    background: linear-gradient(120deg, #F5E8E6, #F9F4EE);
    padding: 55px 35px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 52px;
    margin-bottom: 10px;
}

.hero p {
    font-size: 17px;
    color: #766B65;
}

.product-card {
    background: white;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 15px;
    border: 1px solid #EEE9E4;
}

.product-card img {
    width: 100%;
    height: 190px;
    object-fit: cover;
    border-radius: 10px;
}

.price {
    color: #A52A35;
    font-weight: 700;
    font-size: 19px;
}

.pieces {
    color: #A52A35;
    font-size: 13px;
    font-weight: 600;
}

.stButton > button {
    background: #A52A35;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #81202A;
    color: white;
}

hr {
    border-color: #E9E2DC;
}
</style>
""", unsafe_allow_html=True)


# -------------------- PRODUCT CATALOG --------------------

products = [
    # STARTERS
    {"id": 1, "name": "Chicken Gyoza", "category": "Starters", "price": 6.90, "quantity": "6 pieces", "description": "Japanese dumplings filled with tender chicken and vegetables.", "ingredients": "Chicken, cabbage, ginger, soy sauce", "image": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"},
    {"id": 2, "name": "Vegetable Gyoza", "category": "Starters", "price": 5.90, "quantity": "6 pieces", "description": "Crispy Japanese dumplings with a vegetable filling.", "ingredients": "Cabbage, carrots, mushrooms, ginger", "image": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"},
    {"id": 3, "name": "Edamame", "category": "Starters", "price": 4.50, "quantity": "150 g", "description": "Steamed young soybeans with sea salt.", "ingredients": "Soybeans, sea salt", "image": "https://images.unsplash.com/photo-1515543904379-3d757afe72e4?w=600"},
    {"id": 4, "name": "Miso Soup", "category": "Starters", "price": 3.90, "quantity": "1 bowl", "description": "Traditional Japanese soup with tofu and seaweed.", "ingredients": "Miso, tofu, wakame, spring onion", "image": "https://images.unsplash.com/photo-1547592180-85f173990554?w=600"},
    {"id": 5, "name": "Crispy Tempura", "category": "Starters", "price": 7.90, "quantity": "5 pieces", "description": "Lightly battered and fried Japanese-style vegetables and prawns.", "ingredients": "Prawns, vegetables, tempura batter", "image": "https://images.unsplash.com/photo-1583623025817-d180a2221d0a?w=600"},

    # MAIN DISHES
    {"id": 6, "name": "Salmon Maki", "category": "Main Dishes", "price": 6.50, "quantity": "8 pieces", "description": "Classic sushi rolls filled with fresh salmon.", "ingredients": "Salmon, sushi rice, nori", "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
    {"id": 7, "name": "Tuna Maki", "category": "Main Dishes", "price": 7.00, "quantity": "8 pieces", "description": "Fresh tuna wrapped in seasoned sushi rice and seaweed.", "ingredients": "Tuna, sushi rice, nori", "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
    {"id": 8, "name": "Avocado Maki", "category": "Main Dishes", "price": 5.50, "quantity": "8 pieces", "description": "Fresh and creamy avocado sushi rolls.", "ingredients": "Avocado, sushi rice, nori", "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
    {"id": 9, "name": "Salmon Nigiri", "category": "Main Dishes", "price": 7.50, "quantity": "4 pieces", "description": "Hand-shaped rice topped with fresh salmon.", "ingredients": "Salmon, sushi rice", "image": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"},
    {"id": 10, "name": "Tuna Nigiri", "category": "Main Dishes", "price": 8.00, "quantity": "4 pieces", "description": "Traditional nigiri topped with fresh tuna.", "ingredients": "Tuna, sushi rice", "image": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"},
    {"id": 11, "name": "California Roll", "category": "Main Dishes", "price": 8.90, "quantity": "8 pieces", "description": "A popular inside-out roll with crab and avocado.", "ingredients": "Crab, avocado, cucumber, rice", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 12, "name": "Salmon Avocado Roll", "category": "Main Dishes", "price": 9.50, "quantity": "8 pieces", "description": "A delicious combination of salmon and creamy avocado.", "ingredients": "Salmon, avocado, sushi rice", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 13, "name": "Dragon Roll", "category": "Main Dishes", "price": 12.90, "quantity": "8 pieces", "description": "An impressive roll topped with avocado and special sauce.", "ingredients": "Prawn tempura, avocado, cucumber, sauce", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 14, "name": "Rainbow Roll", "category": "Main Dishes", "price": 13.90, "quantity": "8 pieces", "description": "A colourful roll topped with a selection of fresh fish.", "ingredients": "Salmon, tuna, avocado, crab, rice", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 15, "name": "Salmon Sashimi", "category": "Main Dishes", "price": 11.50, "quantity": "6 slices", "description": "Fresh salmon slices served without rice.", "ingredients": "Fresh salmon", "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
    {"id": 16, "name": "Tuna Sashimi", "category": "Main Dishes", "price": 12.50, "quantity": "6 slices", "description": "Fresh tuna slices prepared in the traditional Japanese style.", "ingredients": "Fresh tuna", "image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"},
    {"id": 17, "name": "Sushi Mix", "category": "Main Dishes", "price": 18.90, "quantity": "16 pieces", "description": "A selection of our most popular sushi creations.", "ingredients": "Salmon, tuna, maki, nigiri", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 18, "name": "Family Sushi Box", "category": "Main Dishes", "price": 34.90, "quantity": "32 pieces", "description": "A generous selection to share with friends and family.", "ingredients": "Salmon, tuna, avocado, maki, nigiri", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},

    # DESSERTS
    {"id": 19, "name": "Mochi Ice Cream", "category": "Desserts", "price": 5.90, "quantity": "3 pieces", "description": "Soft Japanese rice cakes filled with ice cream.", "ingredients": "Rice flour, ice cream", "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"},
    {"id": 20, "name": "Matcha Cheesecake", "category": "Desserts", "price": 6.50, "quantity": "1 slice", "description": "Creamy cheesecake with authentic Japanese matcha.", "ingredients": "Cream cheese, matcha, biscuit", "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600"},
    {"id": 21, "name": "Dorayaki", "category": "Desserts", "price": 5.50, "quantity": "2 pieces", "description": "Traditional Japanese pancakes filled with sweet red bean paste.", "ingredients": "Pancake, red bean paste", "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"},
    {"id": 22, "name": "Mango Mochi", "category": "Desserts", "price": 6.20, "quantity": "3 pieces", "description": "Soft mochi with a sweet mango filling.", "ingredients": "Rice flour, mango", "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"},

    # DRINKS
    {"id": 23, "name": "Ramune Original", "category": "Drinks", "price": 3.50, "quantity": "200 ml", "description": "The iconic Japanese sparkling lemonade.", "ingredients": "Carbonated water, lemon flavour", "image": "https://images.unsplash.com/photo-1513558161293-cdaf765edfd4?w=600"},
    {"id": 24, "name": "Matcha Latte", "category": "Drinks", "price": 4.90, "quantity": "300 ml", "description": "Japanese matcha blended with creamy milk.", "ingredients": "Matcha, milk", "image": "https://images.unsplash.com/photo-1515823064-d6e0c04616a7?w=600"},
    {"id": 25, "name": "Japanese Green Tea", "category": "Drinks", "price": 3.00, "quantity": "300 ml", "description": "Refreshing traditional Japanese green tea.", "ingredients": "Green tea", "image": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"},
    {"id": 26, "name": "Coca-Cola", "category": "Drinks", "price": 2.90, "quantity": "330 ml", "description": "Classic Coca-Cola, served chilled.", "ingredients": "Carbonated soft drink", "image": "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600"},
    {"id": 27, "name": "Mango Iced Tea", "category": "Drinks", "price": 3.90, "quantity": "300 ml", "description": "Cold tea with a refreshing mango flavour.", "ingredients": "Tea, mango, ice", "image": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600"},

    # SET MENUS
    {"id": 28, "name": "Sakura Lunch", "category": "Set Menus", "price": 16.90, "quantity": "14 pieces + 1 drink", "description": "A perfect lunch combination for sushi lovers.", "ingredients": "Salmon maki, tuna nigiri, avocado maki, drink", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 29, "name": "Sushi Lover", "category": "Set Menus", "price": 22.90, "quantity": "22 pieces", "description": "A generous selection of our signature sushi.", "ingredients": "Salmon, tuna, maki, nigiri", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 30, "name": "Sakura Premium", "category": "Set Menus", "price": 29.90, "quantity": "20 pieces + dessert", "description": "Our premium selection with a sweet finish.", "ingredients": "Premium sushi selection, dessert", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
    {"id": 31, "name": "Duo Box", "category": "Set Menus", "price": 32.90, "quantity": "32 pieces", "description": "A sharing box designed for two people.", "ingredients": "Salmon, tuna, avocado, maki, nigiri", "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"},
]


# -------------------- SESSION STATE --------------------

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "page" not in st.session_state:
    st.session_state.page = "Home"


def add_to_cart(product_id):
    st.session_state.cart[product_id] = (
        st.session_state.cart.get(product_id, 0) + 1
    )


def change_quantity(product_id, amount):
    new_quantity = st.session_state.cart.get(product_id, 0) + amount

    if new_quantity <= 0:
        st.session_state.cart.pop(product_id, None)
    else:
        st.session_state.cart[product_id] = new_quantity


def get_product(product_id):
    return next(p for p in products if p["id"] == product_id)


def calculate_total():
    return sum(
        get_product(pid)["price"] * quantity
        for pid, quantity in st.session_state.cart.items()
    )


# -------------------- NAVIGATION --------------------

pages = [
    "Home",
    "Starters",
    "Main Dishes",
    "Desserts",
    "Drinks",
    "Set Menus",
    "Cart"
]

nav_cols = st.columns(len(pages))

for col, page in zip(nav_cols, pages):
    with col:
        if st.button(
            f"{page} {'🛒' if page == 'Cart' else ''}",
            use_container_width=True
        ):
            st.session_state.page = page
            st.rerun()


st.divider()


# -------------------- PRODUCT DISPLAY --------------------

def display_products(category):
    filtered_products = [
        p for p in products if p["category"] == category
    ]

    for i in range(0, len(filtered_products), 3):
        cols = st.columns(3)

        for col, product in zip(cols, filtered_products[i:i + 3]):
            with col:
                st.markdown(f"""
                <div class="product-card">
                    <img src="{product['image']}">
                    <h3>{product['name']}</h3>
                    <p>{product['description']}</p>
                    <p class="pieces">{product['quantity']}</p>
                    <p><b>Ingredients:</b> {product['ingredients']}</p>
                    <p class="price">€{product['price']:.2f}</p>
                </div>
                """, unsafe_allow_html=True)

                if st.button(
                    "Add to Cart",
                    key=f"add_{product['id']}",
                    use_container_width=True
                ):
                    add_to_cart(product["id"])
                    st.success(f"{product['name']} added to cart!")


# -------------------- HOME PAGE --------------------

if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🌸 Sakura Sushi</h1>
        <p>Authentic Japanese flavours, freshly prepared with love.</p>
        <p>Discover our sushi, Japanese specialities and signature creations.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Our Most Popular Dishes")

    popular = [13, 17, 24]
    cols = st.columns(3)

    for col, product_id in zip(cols, popular):
        product = get_product(product_id)

        with col:
            st.image(product["image"], use_container_width=True)
            st.subheader(product["name"])
            st.caption(product["quantity"])
            st.write(f"€{product['price']:.2f}")

            if st.button(
                "Add to Cart",
                key=f"home_{product_id}",
                use_container_width=True
            ):
                add_to_cart(product_id)
                st.success("Added to cart!")


# -------------------- CATEGORY PAGES --------------------

elif st.session_state.page in [
    "Starters", "Main Dishes", "Desserts", "Drinks", "Set Menus"
]:

    descriptions = {
        "Starters": "Start your Japanese dining experience with our delicious appetisers.",
        "Main Dishes": "Discover our selection of freshly prepared sushi and Japanese specialities.",
        "Desserts": "Finish your meal with a touch of Japanese sweetness.",
        "Drinks": "Refresh yourself with our selection of Japanese drinks.",
        "Set Menus": "Enjoy our carefully selected sushi combinations."
    }

    st.title(st.session_state.page)
    st.write(descriptions[st.session_state.page])

    display_products(st.session_state.page)


# -------------------- CART PAGE --------------------

elif st.session_state.page == "Cart":

    st.title("Your Shopping Cart")

    if not st.session_state.cart:
        st.info("Your cart is empty.")
        if st.button("Continue Shopping"):
            st.session_state.page = "Home"
            st.rerun()

    else:
        for product_id, quantity in list(st.session_state.cart.items()):
            product = get_product(product_id)

            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

            with col1:
                st.write(f"**{product['name']}**")
                st.caption(
                    f"€{product['price']:.2f} each · {product['quantity']}"
                )

            with col2:
                if st.button("−", key=f"minus_{product_id}"):
                    change_quantity(product_id, -1)
                    st.rerun()

            with col3:
                st.write(f"**{quantity}**")

            with col4:
                if st.button("+", key=f"plus_{product_id}"):
                    change_quantity(product_id, 1)
                    st.rerun()

            st.write(
                f"Subtotal: €{product['price'] * quantity:.2f}"
            )
            st.divider()

        total = calculate_total()

        st.subheader(f"Total: €{total:.2f}")

        st.markdown("### Delivery Information")

        customer_name = st.text_input("Full Name")
        customer_email = st.text_input("Email Address")
        delivery_address = st.text_area("Delivery Address")

        if st.button(
            "Proceed to Secure Payment",
            use_container_width=True
        ):

            if not customer_name or not customer_email or not delivery_address:
                st.error("Please complete all delivery information.")

            elif "STRIPE_SECRET_KEY" not in st.secrets:
                st.error("Payment is not configured yet. Please contact the restaurant.")

            else:
                try:
                    stripe.api_key = st.secrets["STRIPE_SECRET_KEY"]

                    line_items = []

                    for product_id, quantity in st.session_state.cart.items():
                        product = get_product(product_id)

                        line_items.append({
                            "price_data": {
                                "currency": "eur",
                                "product_data": {
                                    "name": product["name"],
                                    "description": product["quantity"]
                                },
                                "unit_amount": int(product["price"] * 100)
                            },
                            "quantity": quantity
                        })

                    checkout = stripe.checkout.Session.create(
                        payment_method_types=["card"],
                        line_items=line_items,
                        mode="payment",
                        customer_email=customer_email,
                        metadata={
                            "customer_name": customer_name,
                            "delivery_address": delivery_address
                        },
                        success_url=st.secrets["APP_URL"] + "?payment=success",
                        cancel_url=st.secrets["APP_URL"] + "?payment=cancelled"
                    )

                    st.link_button(
                        "Pay securely with Stripe",
                        checkout.url,
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"Payment error: {e}")


# -------------------- FOOTER --------------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:20px; color:#8A817B;">
    <h3>🌸 Sakura Sushi</h3>
    <p>Authentic Japanese cuisine · Fresh ingredients · Made with care</p>
    <p>© 2026 Sakura Sushi. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
