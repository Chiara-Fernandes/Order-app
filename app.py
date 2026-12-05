
import streamlit as st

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
# DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background: #FAF9F6;
    color: #292929;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #292929 !important;
}

.hero {
    background:
    linear-gradient(90deg, rgba(255,255,255,.94),
    rgba(255,255,255,.45)),
    url('https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600')
    center/cover;
    padding: 65px 45px;
    border-radius: 18px;
    margin: 20px 0 35px;
    border: 1px solid #eee5e0;
}

.hero h1 {
    font-size: 48px;
    line-height: 1.2;
}

.hero span {
    color: #A52A35;
}

.hero p {
    color: #665E5A;
    font-size: 17px;
}

.product-card {
    background: white;
    border: 1px solid #EEE8E3;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 8px;
}

.product-name {
    font-family: 'Playfair Display', serif;
    font-size: 21px;
    font-weight: 600;
    margin: 7px 0;
}

.product-description {
    color: #77716D;
    font-size: 13px;
    min-height: 38px;
}

.product-details {
    color: #8B817C;
    font-size: 12px;
    margin-top: 8px;
}

.product-price {
    color: #A52A35;
    font-size: 21px;
    font-weight: 700;
    margin-top: 12px;
}

.stButton button {
    background: #A52A35;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    min-height: 40px;
}

.stButton button:hover {
    background: #81212A;
    color: white;
}

.stButton button:disabled {
    background: #D8D0CD;
    color: #777;
}

div[data-testid="stImage"] img {
    border-radius: 12px;
}

.page-label {
    color: #A52A35;
    text-transform: uppercase;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 700;
}

.cart-card {
    background: white;
    padding: 18px;
    border: 1px solid #EEE8E3;
    border-radius: 13px;
    margin-bottom: 12px;
}

.total-box {
    background: #F5E9E8;
    padding: 22px;
    border-radius: 12px;
    margin: 20px 0;
}

hr {
    border-color: #E9E2DC;
}

footer {
    text-align: center;
    color: #999;
    padding: 30px;
}

@media(max-width: 700px) {
    .hero { padding: 35px 20px; }
    .hero h1 { font-size: 34px; }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# CATALOGUE DES PRODUITS
# pieces = nombre de pièces ou format vendu
# ==========================================

products = [

# ---------------- ENTRÉES ----------------

{
"id": 1, "name": "Chicken Gyoza",
"category": "Entrées", "pieces": "6 pièces",
"description": "Raviolis japonais dorés à la poêle.",
"ingredients": "Poulet, chou, gingembre, sauce soja",
"price": 6.90,
"image": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"
},
{
"id": 2, "name": "Vegetable Gyoza",
"category": "Entrées", "pieces": "6 pièces",
"description": "Raviolis japonais aux légumes.",
"ingredients": "Chou, carotte, champignons, gingembre",
"price": 5.90,
"image": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"
},
{
"id": 3, "name": "Edamame",
"category": "Entrées", "pieces": "1 portion – 150 g",
"description": "Fèves de soja légèrement salées.",
"ingredients": "Edamame, fleur de sel",
"price": 4.50,
"image": "https://images.unsplash.com/photo-1515543904379-3d757afe72e4?w=600"
},
{
"id": 4, "name": "Miso Soup",
"category": "Entrées", "pieces": "1 bol",
"description": "Soupe japonaise traditionnelle.",
"ingredients": "Miso, tofu, algues, ciboule",
"price": 3.90,
"image": "https://images.unsplash.com/photo-1547592180-85f173990554?w=600"
},
{
"id": 5, "name": "Crispy Tempura",
"category": "Entrées", "pieces": "5 pièces",
"description": "Crevettes croustillantes en tempura.",
"ingredients": "Crevettes, farine, sauce tempura",
"price": 7.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},

# ---------------- PLATS ----------------

{
"id": 6, "name": "Salmon Maki",
"category": "Plats", "pieces": "8 pièces",
"description": "Le classique maki au saumon frais.",
"ingredients": "Saumon, riz vinaigré, algue nori",
"price": 6.50,
"image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
},
{
"id": 7, "name": "Tuna Maki",
"category": "Plats", "pieces": "8 pièces",
"description": "Maki au thon délicatement assaisonné.",
"ingredients": "Thon, riz vinaigré, algue nori",
"price": 7.00,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},
{
"id": 8, "name": "Avocado Maki",
"category": "Plats", "pieces": "8 pièces",
"description": "Une recette végétarienne et crémeuse.",
"ingredients": "Avocat, riz, algue nori",
"price": 5.50,
"image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"
},
{
"id": 9, "name": "Salmon Nigiri",
"category": "Plats", "pieces": "4 pièces",
"description": "Tranches de saumon sur riz japonais.",
"ingredients": "Saumon, riz vinaigré",
"price": 7.50,
"image": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"
},
{
"id": 10, "name": "Tuna Nigiri",
"category": "Plats", "pieces": "4 pièces",
"description": "Nigiri au thon frais.",
"ingredients": "Thon, riz vinaigré",
"price": 8.00,
"image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
},
{
"id": 11, "name": "California Crab",
"category": "Plats", "pieces": "8 pièces",
"description": "California roll frais et gourmand.",
"ingredients": "Crabe, avocat, concombre, sésame",
"price": 8.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},
{
"id": 12, "name": "Salmon Avocado Roll",
"category": "Plats", "pieces": "8 pièces",
"description": "L'association du saumon et de l'avocat.",
"ingredients": "Saumon, avocat, riz, sésame",
"price": 9.50,
"image": "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"
},
{
"id": 13, "name": "Dragon Roll",
"category": "Plats", "pieces": "8 pièces",
"description": "Notre spécialité avec une touche croustillante.",
"ingredients": "Crevette, avocat, concombre, sauce",
"price": 12.90,
"image": "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"
},
{
"id": 14, "name": "Rainbow Roll",
"category": "Plats", "pieces": "8 pièces",
"description": "Un assortiment coloré de poissons frais.",
"ingredients": "Saumon, thon, avocat, crabe",
"price": 13.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},
{
"id": 15, "name": "Salmon Sashimi",
"category": "Plats", "pieces": "6 tranches",
"description": "Tranches de saumon frais sans riz.",
"ingredients": "Saumon frais",
"price": 11.50,
"image": "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"
},
{
"id": 16, "name": "Tuna Sashimi",
"category": "Plats", "pieces": "6 tranches",
"description": "Sashimi de thon délicatement découpé.",
"ingredients": "Thon frais",
"price": 12.50,
"image": "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"
},
{
"id": 17, "name": "Sushi Mix",
"category": "Plats", "pieces": "16 pièces",
"description": "Un assortiment idéal pour découvrir notre cuisine.",
"ingredients": "Saumon, thon, maki, nigiri",
"price": 18.90,
"image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
},
{
"id": 18, "name": "Family Sushi Box",
"category": "Plats", "pieces": "32 pièces",
"description": "Un grand assortiment à partager.",
"ingredients": "California, maki, nigiri, saumon, thon",
"price": 34.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},

# ---------------- DESSERTS ----------------

{
"id": 19, "name": "Mochi Ice Cream",
"category": "Desserts", "pieces": "3 pièces",
"description": "Petits gâteaux de riz fourrés à la glace.",
"ingredients": "Pâte de riz, glace",
"price": 5.90,
"image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"
},
{
"id": 20, "name": "Matcha Cheesecake",
"category": "Desserts", "pieces": "1 part",
"description": "Cheesecake délicat au thé matcha.",
"ingredients": "Cream cheese, matcha, biscuit",
"price": 6.50,
"image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600"
},
{
"id": 21, "name": "Dorayaki",
"category": "Desserts", "pieces": "2 pièces",
"description": "Petits pancakes japonais traditionnels.",
"ingredients": "Pâte à pancake, pâte de haricots rouges",
"price": 5.50,
"image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"
},
{
"id": 22, "name": "Mango Mochi",
"category": "Desserts", "pieces": "3 pièces",
"description": "Mochis délicatement parfumés à la mangue.",
"ingredients": "Riz gluant, mangue, crème",
"price": 6.20,
"image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"
},

# ---------------- BOISSONS ----------------

{
"id": 23, "name": "Ramune Original",
"category": "Boissons", "pieces": "200 ml",
"description": "La célèbre limonade japonaise.",
"ingredients": "Boisson gazeuse",
"price": 3.50,
"image": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=600"
},
{
"id": 24, "name": "Matcha Latte",
"category": "Boissons", "pieces": "300 ml",
"description": "Un latte onctueux au matcha japonais.",
"ingredients": "Matcha, lait",
"price": 4.90,
"image": "https://images.unsplash.com/photo-1515823064-d6e0c04616a7?w=600"
},
{
"id": 25, "name": "Japanese Green Tea",
"category": "Boissons", "pieces": "300 ml",
"description": "Thé vert japonais traditionnel.",
"ingredients": "Thé vert",
"price": 3.00,
"image": "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"
},
{
"id": 26, "name": "Coca-Cola",
"category": "Boissons", "pieces": "330 ml",
"description": "Boisson fraîche et pétillante.",
"ingredients": "Boisson gazeuse",
"price": 2.90,
"image": "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600"
},
{
"id": 27, "name": "Mango Iced Tea",
"category": "Boissons", "pieces": "300 ml",
"description": "Thé glacé à la mangue.",
"ingredients": "Thé, mangue",
"price": 3.90,
"image": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600"
},

# ---------------- FORMULES ----------------

{
"id": 28, "name": "Sakura Lunch",
"category": "Formules", "pieces": "14 pièces + 1 boisson",
"description": "La formule idéale pour une pause déjeuner.",
"ingredients": "8 maki saumon, 4 nigiri, 2 gyoza, boisson",
"price": 16.90,
"image": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"
},
{
"id": 29, "name": "Sushi Lover",
"category": "Formules", "pieces": "22 pièces",
"description": "Une sélection généreuse de nos classiques.",
"ingredients": "8 California, 8 maki, 6 nigiri",
"price": 22.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
},
{
"id": 30, "name": "Sakura Premium",
"category": "Formules", "pieces": "20 pièces + dessert",
"description": "Notre expérience japonaise premium.",
"ingredients": "8 Dragon Roll, 6 sashimi, 6 nigiri, 1 dessert",
"price": 29.90,
"image": "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"
},
{
"id": 31, "name": "Duo Box",
"category": "Formules", "pieces": "32 pièces",
"description": "Un assortiment gourmand à partager à deux.",
"ingredients": "16 California, 8 maki, 8 nigiri",
"price": 32.90,
"image": "https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"
}
]


# ==========================================
# SESSION STATE
# ==========================================

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "page" not in st.session_state:
    st.session_state.page = "Accueil"


def add_to_cart(product_id):
    cart = st.session_state.cart
    cart[product_id] = cart.get(product_id, 0) + 1


def change_quantity(product_id, amount):
    cart = st.session_state.cart
    quantity = cart.get(product_id, 0) + amount

    if quantity <= 0:
        cart.pop(product_id, None)
    else:
        cart[product_id] = quantity


def get_product(product_id):
    return next(
        p for p in products if p["id"] == product_id
    )


def calculate_total():
    return sum(
        get_product(pid)["price"] * quantity
        for pid, quantity in st.session_state.cart.items()
    )


# ==========================================
# NAVIGATION
# ==========================================

st.markdown("""
<h1 style="font-size:34px;margin-bottom:0;">
🌸 SAKURA <span style="color:#A52A35;">SUSHI</span>
</h1>
<p style="color:#888;margin-top:0;">
Japanese food experience · Freshly prepared
</p>
""", unsafe_allow_html=True)

pages = [
    ("Accueil", "⌂"),
    ("Entrées", "🥢"),
    ("Plats", "🍣"),
    ("Desserts", "🍡"),
    ("Boissons", "🍵"),
    ("Formules", "🍱"),
    ("Panier", "🛒")
]

nav_columns = st.columns(len(pages))

for column, (page_name, symbol) in zip(nav_columns, pages):
    with column:
        count = sum(st.session_state.cart.values())

        label = (
            f"{symbol} Panier ({count})"
            if page_name == "Panier"
            else f"{symbol} {page_name}"
        )

        if st.button(
            label,
            key=f"nav_{page_name}",
            use_container_width=True
        ):
            st.session_state.page = page_name
            st.rerun()

st.divider()


# ==========================================
# DISPLAY PRODUCTS
# ==========================================

def display_products(category):

    selected = [
        p for p in products
        if p["category"] == category
    ]

    for start in range(0, len(selected), 3):

        columns = st.columns(3)

        for column, product in zip(
            columns, selected[start:start+3]
        ):

            with column:

                st.image(
                    product["image"],
                    use_container_width=True
                )

                st.markdown(
                    f"""
                    <div class="product-card">
                        <div class="page-label">
                            {product['category']}
                        </div>
                        <div class="product-name">
                            {product['name']}
                        </div>
                        <div class="product-description">
                            {product['description']}
                        </div>
                        <div class="product-details">
                            🍣 {product['pieces']}<br>
                            <b>Ingredients:</b> {product['ingredients']}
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
                    key=f"product_{product['id']}",
                    use_container_width=True
                ):
                    add_to_cart(product["id"])
                    st.toast(
                        f"{product['name']} added to your cart!"
                    )
                    st.rerun()


# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "Accueil":

    st.markdown("""
    <div class="hero">
        <h1>Discover the art of<br>
        <span>Japanese cuisine.</span></h1>
        <p>Fresh ingredients. Authentic flavours. A little taste of Japan.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Welcome to Sakura Sushi 🌸")
    st.write(
        "Discover our selection of Japanese specialities, "
        "prepared with fresh ingredients and care."
    )

    st.markdown("### Explore our menu")

    home_categories = [
        ("Entrées", "🥢", "Start your experience."),
        ("Plats", "🍣", "Discover our sushi selection."),
        ("Desserts", "🍡", "A sweet Japanese touch."),
        ("Boissons", "🍵", "Refresh yourself."),
        ("Formules", "🍱", "Enjoy our special combinations.")
    ]

    cols = st.columns(3)

    for i, (category, emoji, description) in enumerate(home_categories):

        with cols[i % 3]:

            st.markdown(
                f"""
                <div class="product-card" style="padding:25px;">
                    <div style="font-size:35px;">{emoji}</div>
                    <h3>{category}</h3>
                    <p style="color:#777;">{description}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                f"Discover {category} →",
                key=f"home_{category}",
                use_container_width=True
            ):
                st.session_state.page = category
                st.rerun()

    st.markdown("---")
    st.markdown("## Our favourites")

    # Produits mis en avant
    featured_ids = [13, 17, 24]

    featured_cols = st.columns(3)

    for col, product_id in zip(featured_cols, featured_ids):

        product = get_product(product_id)

        with col:
            st.image(
                product["image"],
                use_container_width=True
            )
            st.markdown(f"### {product['name']}")
            st.caption(product["pieces"])
            st.markdown(
                f"**{product['price']:.2f} €**"
            )

            if st.button(
                "Add to cart",
                key=f"featured_{product_id}",
                use_container_width=True
            ):
                add_to_cart(product_id)
                st.rerun()


# ==========================================
# CATEGORY PAGES
# ==========================================

elif st.session_state.page in [
    "Entrées", "Plats", "Desserts", "Boissons", "Formules"
]:

    category = st.session_state.page

    category_titles = {
        "Entrées": "Japanese starters",
        "Plats": "Our sushi & Japanese dishes",
        "Desserts": "A sweet Japanese moment",
        "Boissons": "Japanese drinks",
        "Formules": "Our special menus"
    }

    category_descriptions = {
        "Entrées": "Begin your meal with our Japanese starters.",
        "Plats": "Discover our maki, nigiri, sashimi and signature rolls.",
        "Desserts": "Finish your experience with a sweet treat.",
        "Boissons": "Discover refreshing Japanese drinks.",
        "Formules": "Generous combinations at special prices."
    }

    st.markdown(
        f'<div class="page-label">SAKURA SUSHI · {category}</div>',
        unsafe_allow_html=True
    )

    st.title(category_titles[category])
    st.write(category_descriptions[category])

    st.divider()

    display_products(category)


# ==========================================
# CART PAGE
# ==========================================

elif st.session_state.page == "Panier":

    st.markdown('<div class="page-label">SAKURA SUSHI</div>',
                unsafe_allow_html=True)

    st.title("Your shopping cart")
    st.write("Review your order before checkout.")

    if not st.session_state.cart:

        st.info("Your cart is empty. Discover our menu!")

        if st.button("← Return to menu"):
            st.session_state.page = "Accueil"
            st.rerun()

    else:

        for product_id in list(st.session_state.cart.keys()):

            product = get_product(product_id)
            quantity = st.session_state.cart[product_id]

            col1, col2, col3 = st.columns([1, 3, 1])

            with col1:
                st.image(
                    product["image"],
                    use_container_width=True
                )

            with col2:
                st.markdown(f"### {product['name']}")
                st.caption(
                    f"{product['pieces']} · {product['price']:.2f} € / item"
                )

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
                        st.session_state.cart.pop(product_id)
                        st.rerun()

            with col3:
                st.markdown(
                    f"**{product['price'] * quantity:.2f} €**"
                )

            st.divider()

        total = calculate_total()

        st.markdown(
            f"""
            <div class="total-box">
                <div style="display:flex;justify-content:space-between;">
                    <span>Subtotal</span>
                    <b>{total:.2f} €</b>
                </div>
                <div style="display:flex;justify-content:space-between;
                font-size:25px;color:#A52A35;margin-top:15px;">
                    <b>Total</b><b>{total:.2f} €</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("## Delivery information")

        name = st.text_input("Full name", key="customer_name")
        email = st.text_input("Email address", key="customer_email")
        address = st.text_area("Delivery address", key="customer_address")

        if st.button(
            "Proceed to secure payment →",
            use_container_width=True
        ):

            if not name or not email or not address:
                st.error("Please complete all delivery information.")

            elif "@" not in email:
                st.error("Please enter a valid email address.")

            else:

                try:
                    import stripe

                    stripe.api_key = st.secrets["STRIPE_SECRET_KEY"]

                    line_items = []

                    for product_id, quantity in st.session_state.cart.items():

                        product = get_product(product_id)

                        line_items.append({
                            "price_data": {
                                "currency": "eur",
                                "product_data": {
                                    "name": product["name"],
                                    "description": product["pieces"]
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
                        line_items=line_items,
                        mode="payment",
                        customer_email=email,
                        metadata={
                            "customer_name": name,
                            "delivery_address": address
                        },
                        success_url=app_url,
                        cancel_url=app_url
                    )

                    st.link_button(
                        "Pay securely with Stripe",
                        checkout.url,
                        use_container_width=True
                    )

                except Exception as error:
                    st.error(
                        "Unable to create payment session. "
                        "Please check your Stripe settings. "
                        + str(error)
                    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:25px;color:#999;">
    <h3>🌸 SAKURA SUSHI</h3>
    <p>Japanese cuisine · Fresh ingredients · Made with love</p>
    <p>© 2026 Sakura Sushi</p>
</div>
""", unsafe_allow_html=True)
