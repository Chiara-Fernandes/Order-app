
import os
import streamlit as st
from google import genai
from google.genai import types

# ==========================================================
# SAKURA SUSHI - Japanese restaurant ordering website
# + GEMINI AI CHATBOT
# ==========================================================

st.set_page_config(
    page_title="Sakura Sushi",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

GEMINI_MODEL = "gemini-3.5-flash-lite"


# ==========================================================
# GEMINI CONFIGURATION
# ==========================================================

def get_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
        if key:
            return key

        key = st.secrets.get("gemini", {}).get("api_key", "")
        if key:
            return key

    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY", "")


def get_gemini_client():
    api_key = get_api_key()

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


# ==========================================================
# DESIGN
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --background: #FAF9F6;
    --dark: #292725;
    --muted: #817A75;
    --red: #A52A35;
    --red-dark: #81212A;
    --border: #EEE8E3;
}

.stApp {
    background: var(--background);
    color: var(--dark);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 35px;
    font-weight: 700;
    letter-spacing: 2px;
}

.brand span {
    color: var(--red);
}

.subtitle {
    color: var(--muted);
    font-size: 12px;
    letter-spacing: 2px;
    margin-top: -12px;
}

.hero {
    background:
        linear-gradient(90deg, rgba(255,255,255,.95), rgba(255,255,255,.55)),
        url("https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600")
        center/cover;

    padding: 65px 45px;
    border-radius: 16px;
    border: 1px solid var(--border);
    margin: 25px 0 35px;
}

.hero h1 {
    font-size: 48px;
    line-height: 1.15;
}

.hero p {
    color: #625B56;
    font-size: 16px;
    max-width: 520px;
}

.eyebrow {
    color: var(--red);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.product-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px;
    min-height: 210px;
    margin-bottom: 10px;
}

.product-name {
    font-family: 'Playfair Display', serif;
    font-size: 21px;
    font-weight: 600;
    margin: 5px 0;
}

.product-description {
    font-size: 13px;
    color: var(--muted);
    min-height: 38px;
    line-height: 1.5;
}

.product-info {
    font-size: 12px;
    color: #8B817C;
    margin-top: 10px;
    line-height: 1.6;
}

.product-price {
    color: var(--red);
    font-size: 21px;
    font-weight: 700;
    margin-top: 12px;
}

div[data-testid="stImage"] {
    width: 100%;
}

div[data-testid="stImage"] img {
    width: 100%;
    aspect-ratio: 4 / 3;
    height: auto;
    object-fit: cover;
    border-radius: 12px;
    display: block;
}

.stButton button {
    background: var(--red);
    color: white !important;
    border: 1px solid var(--red);
    border-radius: 8px;
    min-height: 42px;
    font-weight: 600;
}

.stButton button:hover {
    background: var(--red-dark);
    border-color: var(--red-dark);
}

.total-box {
    background: #F5E9E8;
    padding: 22px;
    border-radius: 12px;
    margin: 20px 0;
}

.total-final {
    display: flex;
    justify-content: space-between;
    font-size: 24px;
    font-weight: 700;
    color: var(--red);
    margin-top: 12px;
}

.cart-item {
    background: white;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 15px;
}

.chatbot-intro {
    background: #F5E9E8;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 15px;
}

hr {
    border-color: var(--border);
}

@media (max-width: 700px) {

    .hero {
        padding: 30px 20px;
    }

    .hero h1 {
        font-size: 34px;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# PRODUCTS
# Format: id, name, category, quantity,
# description, ingredients, price, image
# ==========================================================

products = [

    # STARTERS

    (1, "Chicken Gyoza", "Starters", "6 pieces",
     "Japanese dumplings with a crispy golden base.",
     "Chicken, cabbage, ginger", 6.90,
     "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=800"),

    (2, "Vegetable Gyoza", "Starters", "6 pieces",
     "Japanese dumplings filled with fresh vegetables.",
     "Cabbage, carrot, mushrooms", 5.90,
     "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=800"),

    (3, "Edamame", "Starters", "150 g",
     "Steamed young soybeans with sea salt.",
     "Edamame, sea salt", 4.50,
     "https://images.unsplash.com/photo-1515543904379-3d757afe72e4?w=800"),

    (4, "Miso Soup", "Starters", "1 bowl",
     "Traditional Japanese miso soup.",
     "Miso, tofu, seaweed, spring onion", 3.90,
     "https://images.unsplash.com/photo-1547592180-85f173990554?w=800"),

    (5, "Crispy Tempura", "Starters", "5 pieces",
     "Lightly battered prawns, fried until golden.",
     "Prawns, tempura batter", 7.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),


    # MAIN DISHES

    (6, "Salmon Maki", "Main Dishes", "8 pieces",
     "Classic maki rolls filled with fresh salmon.",
     "Salmon, rice, nori", 6.50,
     "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800"),

    (7, "Tuna Maki", "Main Dishes", "8 pieces",
     "Japanese maki rolls with fresh tuna.",
     "Tuna, rice, nori", 7.00,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),

    (8, "Avocado Maki", "Main Dishes", "8 pieces",
     "A creamy and delicious vegetarian maki roll.",
     "Avocado, rice, nori", 5.50,
     "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800"),

    (9, "Salmon Nigiri", "Main Dishes", "4 pieces",
     "Fresh salmon served over hand-shaped sushi rice.",
     "Salmon, seasoned rice", 7.50,
     "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=800"),

    (10, "Tuna Nigiri", "Main Dishes", "4 pieces",
     "Fresh tuna served over Japanese sushi rice.",
     "Tuna, seasoned rice", 8.00,
     "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800"),

    (11, "California Crab", "Main Dishes", "8 pieces",
     "A fresh California roll with a creamy filling.",
     "Crab, avocado, cucumber, sesame", 8.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),

    (12, "Salmon Avocado Roll", "Main Dishes", "8 pieces",
     "A perfect combination of salmon and avocado.",
     "Salmon, avocado, rice, sesame", 9.50,
     "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800"),

    (13, "Dragon Roll", "Main Dishes", "8 pieces",
     "One of our signature rolls with a rich flavour.",
     "Prawn, avocado, cucumber, sauce", 12.90,
     "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800"),

    (14, "Rainbow Roll", "Main Dishes", "8 pieces",
     "A colourful selection of fresh fish and sushi rice.",
     "Salmon, tuna, avocado, crab", 13.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),

    (15, "Salmon Sashimi", "Main Dishes", "6 slices",
     "Freshly sliced salmon, served without rice.",
     "Fresh salmon", 11.50,
     "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=800"),

    (16, "Tuna Sashimi", "Main Dishes", "6 slices",
     "Freshly sliced tuna, served without rice.",
     "Fresh tuna", 12.50,
     "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=800"),

    (17, "Sushi Mix", "Main Dishes", "16 pieces",
     "A selection of our Japanese sushi favourites.",
     "Salmon, tuna, maki, nigiri", 18.90,
     "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800"),

    (18, "Family Sushi Box", "Main Dishes", "32 pieces",
     "A generous sushi selection made for sharing.",
     "California rolls, maki, nigiri", 34.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),


    # DESSERTS

    (19, "Mochi Ice Cream", "Desserts", "3 pieces",
     "Soft rice cakes filled with delicious ice cream.",
     "Rice dough, ice cream", 5.90,
     "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800"),

    (20, "Matcha Cheesecake", "Desserts", "1 slice",
     "Creamy cheesecake flavoured with Japanese matcha.",
     "Cream cheese, matcha, biscuit", 6.50,
     "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800"),

    (21, "Dorayaki", "Desserts", "2 pieces",
     "Traditional Japanese pancakes with sweet filling.",
     "Pancake, red bean paste", 5.50,
     "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800"),

    (22, "Mango Mochi", "Desserts", "3 pieces",
     "Soft Japanese mochi with a mango flavour.",
     "Rice dough, mango, cream", 6.20,
     "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=800"),


    # DRINKS

    (23, "Ramune Original", "Drinks", "200 ml",
     "The famous Japanese sparkling lemonade.",
     "Carbonated soft drink", 3.50,
     "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=800"),

    (24, "Matcha Latte", "Drinks", "300 ml",
     "A smooth and creamy Japanese matcha latte.",
     "Matcha, milk", 4.90,
     "https://images.unsplash.com/photo-1515823064-d6e0c04616a7?w=800"),

    (25, "Japanese Green Tea", "Drinks", "300 ml",
     "Traditional Japanese green tea.",
     "Green tea", 3.00,
     "https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=800"),

    (26, "Coca-Cola", "Drinks", "330 ml",
     "A chilled and sparkling classic.",
     "Carbonated soft drink", 2.90,
     "https://images.unsplash.com/photo-1554866585-cd94860890b7?w=800"),

    (27, "Mango Iced Tea", "Drinks", "300 ml",
     "Refreshing iced tea with mango flavour.",
     "Tea, mango", 3.90,
     "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=800"),


    # SET MENUS

    (28, "Sakura Lunch", "Set Menus", "14 pieces + 1 drink",
     "The perfect combination for a delicious lunch.",
     "Salmon maki, nigiri, gyoza, drink", 16.90,
     "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800"),

    (29, "Sushi Lover", "Set Menus", "22 pieces",
     "A generous selection of our favourite classics.",
     "California rolls, maki, nigiri", 22.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),

    (30, "Sakura Premium", "Set Menus", "20 pieces + dessert",
     "Our premium Japanese food experience.",
     "Dragon roll, sashimi, nigiri, dessert", 29.90,
     "https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=800"),

    (31, "Duo Box", "Set Menus", "32 pieces",
     "A generous assortment made to share.",
     "California rolls, maki, nigiri", 32.90,
     "https://images.unsplash.com/photo-1553621042-f6e147245754?w=800"),

]

PRODUCTS = {p[0]: p for p in products}

CATEGORIES = [
    "Starters",
    "Main Dishes",
    "Desserts",
    "Drinks",
    "Set Menus"
]


# ==========================================================
# SESSION STATE
# ==========================================================

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "confirmation" not in st.session_state:
    st.session_state.confirmation = None

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

if "gemini_chat" not in st.session_state:
    st.session_state.gemini_chat = None


# ==========================================================
# GENERAL FUNCTIONS
# ==========================================================

def money(amount):
    return f"€{amount:.2f}"


def add_to_cart(product_id):

    st.session_state.cart[product_id] = (
        st.session_state.cart.get(product_id, 0) + 1
    )


def update_quantity(product_id, amount):

    new_quantity = (
        st.session_state.cart.get(product_id, 0) + amount
    )

    if new_quantity <= 0:
        st.session_state.cart.pop(product_id, None)

    else:
        st.session_state.cart[product_id] = new_quantity


def get_cart_count():

    return sum(st.session_state.cart.values())


def get_total():

    return sum(
        PRODUCTS[pid][6] * quantity
        for pid, quantity in st.session_state.cart.items()
    )


def navigate(page):

    st.session_state.page = page
    st.rerun()


# ==========================================================
# GEMINI CHATBOT
# ==========================================================

def build_menu_context():

    menu = []

    for product in products:

        pid, name, category, quantity, description, ingredients, price, image = product

        menu.append(
            f"""
            Product: {name}
            Category: {category}
            Portion: {quantity}
            Description: {description}
            Ingredients: {ingredients}
            Price: {money(price)}
            """
        )

    return "\n".join(menu)


def create_gemini_chat():

    client = get_gemini_client()

    if client is None:
        return None

    system_instruction = f"""
    You are Sakura Assistant, the virtual assistant of Sakura Sushi,
    a Japanese restaurant.

    YOUR ROLE:

    1. Help customers discover the menu.
    2. Recommend sushi, starters, desserts and drinks.
    3. Explain ingredients and portions.
    4. Provide accurate prices.
    5. Suggest combinations and set menus.
    6. Explain how to use the shopping cart.
    7. Help customers understand the demo checkout.

    IMPORTANT RULES:

    - Be friendly, polite and welcoming.
    - Reply in the same language as the customer.
    - You can communicate in English, French and Vietnamese.
    - Only recommend products listed in the official menu.
    - Never invent prices or ingredients.
    - Never invent discounts or promotions.
    - Never invent delivery times or opening hours.
    - If you do not know something, say so honestly.
    - All prices are in euros.
    - The website uses a demo checkout.
    - No real payment or delivery is arranged.
    - You cannot directly modify the shopping cart.
    - Tell customers to use the Add to cart buttons.

    OFFICIAL SAKURA SUSHI MENU:

    {build_menu_context()}
    """

    return client.chats.create(
        model=GEMINI_MODEL,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            max_output_tokens=700
        )
    )


def get_gemini_response(user_message):

    if st.session_state.gemini_chat is None:

        st.session_state.gemini_chat = create_gemini_chat()

    if st.session_state.gemini_chat is None:

        return (
            "The chatbot is not configured yet. "
            "Please add your Gemini API key."
        )

    try:

        response = st.session_state.gemini_chat.send_message(
            user_message
        )

        if response.text:
            return response.text

        return "Sorry, I could not generate an answer."

    except Exception as error:

        print(f"Gemini API error: {error}")

        return (
            "Sorry, the assistant is temporarily unavailable. "
            "Please try again later."
        )


def display_chatbot():

    st.markdown(
        '<div class="eyebrow">SAKURA SUSHI · AI ASSISTANT</div>',
        unsafe_allow_html=True
    )

    st.title("🌸 Sakura Assistant")

    st.markdown(
        """
        <div class="chatbot-intro">
            Hello! Welcome to Sakura Sushi.
            Ask me anything about our menu, ingredients or prices.
            I will be happy to help you choose your meal! 🍣
        </div>
        """,
        unsafe_allow_html=True
    )

    if not get_api_key():

        st.warning(
            "Gemini API key not found. "
            "Please configure GEMINI_API_KEY to activate the chatbot."
        )

    # Display previous messages

    for message in st.session_state.chat_messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # New user message

    prompt = st.chat_input(
        "Ask Sakura Assistant..."
    )

    if prompt:

        st.session_state.chat_messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Sakura Assistant is thinking..."):

                answer = get_gemini_response(prompt)

            st.markdown(answer)

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": answer
        })

    # Clear conversation

    if st.session_state.chat_messages:

        if st.button(
            "🗑️ Clear conversation",
            key="clear_chat"
        ):

            st.session_state.chat_messages = []
            st.session_state.gemini_chat = None

            st.rerun()


# ==========================================================
# HEADER
# ==========================================================

header_left, header_right = st.columns([3, 1])

with header_left:

    st.markdown(
        '<div class="brand">🌸 SAKURA <span>SUSHI</span></div>'
        '<div class="subtitle">'
        'JAPANESE FOOD EXPERIENCE · FRESHLY PREPARED'
        '</div>',
        unsafe_allow_html=True
    )

with header_right:

    st.markdown(
        f"<div style='text-align:right;padding-top:15px;'>"
        f"🛒 <b>{get_cart_count()}</b> items</div>",
        unsafe_allow_html=True
    )

st.write("")


# ==========================================================
# NAVIGATION
# ==========================================================

navigation = [

    ("Home", "⌂"),
    ("Starters", "🥢"),
    ("Main Dishes", "🍣"),
    ("Desserts", "🍡"),
    ("Drinks", "🍵"),
    ("Set Menus", "🍱"),
    ("Cart", "🛒"),
    ("Chatbot", "💬")

]

nav_cols = st.columns(len(navigation))

for col, (page, icon) in zip(nav_cols, navigation):

    with col:

        label = f"{icon} {page}"

        if page == "Cart":
            label = f"🛒 Cart ({get_cart_count()})"

        if st.button(
            label,
            key=f"nav_{page}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.page == page
                else "secondary"
            )
        ):

            navigate(page)

st.divider()


# ==========================================================
# PRODUCT DISPLAY
# ==========================================================

def display_products(category):

    selected = [
        p for p in products
        if p[2] == category
    ]

    for start in range(0, len(selected), 3):

        columns = st.columns(3)

        for col, product in zip(
            columns,
            selected[start:start + 3]
        ):

            pid, name, cat, pieces, desc, ingredients, price, image = product

            with col:

                st.image(
                    image,
                    use_container_width=True
                )

                st.markdown(
                    f"""
                    <div class="product-card">

                        <div class="eyebrow">{cat}</div>

                        <div class="product-name">{name}</div>

                        <div class="product-description">
                            {desc}
                        </div>

                        <div class="product-info">
                            🍣 <b>{pieces}</b><br>
                            Ingredients: {ingredients}
                        </div>

                        <div class="product-price">
                            {money(price)}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "＋ Add to cart",
                    key=f"add_{pid}",
                    use_container_width=True
                ):

                    add_to_cart(pid)
                    st.rerun()


# ==========================================================
# HOME PAGE
# ==========================================================

if st.session_state.page == "Home":

    st.markdown(
        """
        <div class="hero">

            <div class="eyebrow">
                WELCOME TO SAKURA SUSHI
            </div>

            <h1>
                Discover the art of<br>
                <span style="color:#A52A35;">
                    Japanese cuisine.
                </span>
            </h1>

            <p>
                Fresh ingredients. Authentic flavours.
                A little taste of Japan.
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("## A little taste of Japan 🌸")

    st.write(
        "Explore our Japanese specialities, from freshly prepared sushi "
        "to traditional desserts and refreshing drinks."
    )

    st.markdown("### Explore our menu")

    descriptions = {

        "Starters": (
            "🥢",
            "Start your meal with Japanese favourites."
        ),

        "Main Dishes": (
            "🍣",
            "Discover our sushi and signature rolls."
        ),

        "Desserts": (
            "🍡",
            "Finish your meal with something sweet."
        ),

        "Drinks": (
            "🍵",
            "Refreshing drinks to accompany your meal."
        ),

        "Set Menus": (
            "🍱",
            "Generous combinations, perfect for sharing."
        )

    }

    category_columns = st.columns(3)

    for index, category in enumerate(CATEGORIES):

        emoji, description = descriptions[category]

        with category_columns[index % 3]:

            st.markdown(
                f"""
                <div class="product-card"
                     style="min-height:130px;">

                    <div style="font-size:30px;">
                        {emoji}
                    </div>

                    <div class="product-name">
                        {category}
                    </div>

                    <div class="product-description">
                        {description}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                f"Discover {category} →",
                key=f"category_{category}",
                use_container_width=True
            ):

                navigate(category)

    st.divider()

    st.markdown("## Customer favourites")

    favourites = [13, 17, 24]

    favourite_columns = st.columns(3)

    for col, pid in zip(
        favourite_columns,
        favourites
    ):

        product = PRODUCTS[pid]

        with col:

            st.image(
                product[7],
                use_container_width=True
            )

            st.markdown(f"### {product[1]}")

            st.caption(product[3])

            st.markdown(
                f"**{money(product[6])}**"
            )

            if st.button(
                "Add to cart",
                key=f"favourite_{pid}",
                use_container_width=True
            ):

                add_to_cart(pid)
                st.rerun()


# ==========================================================
# CATEGORY PAGES
# ==========================================================

elif st.session_state.page in CATEGORIES:

    category = st.session_state.page

    titles = {

        "Starters": "Japanese Starters",

        "Main Dishes": "Our Sushi & Japanese Dishes",

        "Desserts": "A Sweet Japanese Moment",

        "Drinks": "Japanese Drinks",

        "Set Menus": "Our Special Set Menus"

    }

    subtitles = {

        "Starters":
            "Begin your meal with our Japanese starters.",

        "Main Dishes":
            "Discover our maki, nigiri, sashimi and signature rolls.",

        "Desserts":
            "Finish your experience with a delicious treat.",

        "Drinks":
            "Refreshing drinks to accompany your meal.",

        "Set Menus":
            "Generous combinations, perfect for lunch or sharing."

    }

    st.markdown(
        f'<div class="eyebrow">'
        f'SAKURA SUSHI · {category.upper()}'
        f'</div>',
        unsafe_allow_html=True
    )

    st.title(titles[category])

    st.write(subtitles[category])

    st.divider()

    display_products(category)


# ==========================================================
# CART PAGE
# ==========================================================

elif st.session_state.page == "Cart":

    st.markdown(
        '<div class="eyebrow">'
        'SAKURA SUSHI · YOUR ORDER'
        '</div>',
        unsafe_allow_html=True
    )

    st.title("Your Shopping Cart")

    st.write("Review your order before checkout.")

    if not st.session_state.cart:

        st.info("Your cart is currently empty.")

        if st.button("← Return to menu"):
            navigate("Home")

    else:

        for pid in list(st.session_state.cart.keys()):

            product = PRODUCTS[pid]

            quantity = st.session_state.cart[pid]

            st.markdown(
                '<div class="cart-item">',
                unsafe_allow_html=True
            )

            image_col, details_col, price_col = st.columns(
                [1, 3, 1]
            )

            with image_col:

                st.image(
                    product[7],
                    width=130
                )

            with details_col:

                st.markdown(f"### {product[1]}")

                st.caption(
                    f"{product[3]} · "
                    f"{money(product[6])} per item"
                )

                q1, q2, q3, q4 = st.columns(
                    [1, 1, 1, 2]
                )

                with q1:

                    if st.button(
                        "−",
                        key=f"minus_{pid}"
                    ):

                        update_quantity(pid, -1)
                        st.rerun()

                with q2:

                    st.markdown(f"**{quantity}**")

                with q3:

                    if st.button(
                        "+",
                        key=f"plus_{pid}"
                    ):

                        update_quantity(pid, 1)
                        st.rerun()

                with q4:

                    if st.button(
                        "Remove",
                        key=f"remove_{pid}"
                    ):

                        st.session_state.cart.pop(pid, None)
                        st.rerun()

            with price_col:

                st.markdown(
                    f"**{money(product[6] * quantity)}**"
                )

            st.markdown(
                "</div>",
                unsafe_allow_html=True
            )

        total = get_total()

        st.markdown(
            f"""
            <div class="total-box">

                <div style="
                    display:flex;
                    justify-content:space-between;
                ">

                    <span>Subtotal</span>
                    <b>{money(total)}</b>

                </div>

                <div class="total-final">

                    <span>Total</span>
                    <span>{money(total)}</span>

                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("## Delivery Information")

        name = st.text_input("Full name")

        email = st.text_input("Email address")

        address = st.text_area("Delivery address")

        notes = st.text_area(
            "Order notes (optional)"
        )

        st.caption(
            "Demo checkout only. This version does not process "
            "real payments or arrange actual delivery."
        )

        if st.button(
            "Place Order →",
            type="primary",
            use_container_width=True
        ):

            if (
                not name.strip()
                or not email.strip()
                or not address.strip()
            ):

                st.error(
                    "Please complete your name, email "
                    "and delivery address."
                )

            elif (
                "@" not in email
                or "." not in email.split("@")[-1]
            ):

                st.error(
                    "Please enter a valid email address."
                )

            else:

                order_items = []

                for pid, quantity in st.session_state.cart.items():

                    product = PRODUCTS[pid]

                    order_items.append({

                        "name": product[1],

                        "quantity": quantity,

                        "price": product[6] * quantity

                    })

                st.session_state.confirmation = {

                    "name": name,

                    "email": email,

                    "address": address,

                    "notes": notes,

                    "items": order_items,

                    "total": total

                }

                st.session_state.cart = {}

                st.rerun()


# ==========================================================
# CHATBOT PAGE
# ==========================================================

elif st.session_state.page == "Chatbot":

    display_chatbot()


# ==========================================================
# ORDER CONFIRMATION
# ==========================================================

if st.session_state.confirmation:

    order = st.session_state.confirmation

    st.success(
        "Your demo order has been placed successfully!"
    )

    with st.expander(
        "View your order confirmation",
        expanded=True
    ):

        st.markdown(
            f"### Thank you, {order['name']}!"
        )

        st.write(
            f"Email: {order['email']}"
        )

        st.write(
            f"Delivery address: {order['address']}"
        )

        st.divider()

        for item in order["items"]:

            st.write(
                f"- {item['name']} × {item['quantity']} "
                f"— {money(item['price'])}"
            )

        st.markdown(
            f"### Total: {money(order['total'])}"
        )

        if order["notes"]:

            st.write(
                f"Notes: {order['notes']}"
            )

        st.caption(
            "Demo order only. No payment has been collected."
        )

    if st.button(
        "Start a new order",
        use_container_width=True
    ):

        st.session_state.confirmation = None

        navigate("Home")


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:25px;
        color:#999;
    ">

        <h3>🌸 SAKURA SUSHI</h3>

        <p>
            Japanese cuisine · Fresh ingredients · Made with love
        </p>

        <p>© 2026 Sakura Sushi</p>

    </div>
    """,
    unsafe_allow_html=True
)
