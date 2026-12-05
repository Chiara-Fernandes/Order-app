
import streamlit as st

st.set_page_config(
    page_title="Sakura Sushi",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# LANGUAGE
# ==========================================

if "lang" not in st.session_state:
    st.session_state.lang = "English"

lang = st.selectbox(
    "Language / Ngôn ngữ",
    ["English", "Tiếng Việt"],
    key="language_selector",
    index=0 if st.session_state.lang == "English" else 1
)
st.session_state.lang = lang
L = "en" if lang == "English" else "vi"

T = {
    "en": {
        "tagline": "Japanese food experience · Freshly prepared",
        "home": "Home",
        "starters": "Starters",
        "main": "Sushi & Main Dishes",
        "desserts": "Desserts",
        "drinks": "Drinks",
        "menus": "Set Menus",
        "cart": "Cart",
        "welcome": "Welcome to Sakura Sushi 🌸",
        "hero": "Discover the art of",
        "hero2": "Japanese cuisine.",
        "hero_desc": "Fresh ingredients. Authentic flavours. A little taste of Japan.",
        "intro": "Discover our selection of Japanese specialities, prepared with fresh ingredients and care.",
        "explore": "Explore our menu",
        "favourites": "Our favourites",
        "discover": "Discover",
        "add": "＋ Add to cart",
        "added": "added to your cart!",
        "ingredients": "Ingredients",
        "empty": "Your cart is empty. Discover our menu!",
        "return": "← Return to menu",
        "your_cart": "Your shopping cart",
        "review": "Review your order before checkout.",
        "remove": "Remove",
        "subtotal": "Subtotal",
        "total": "Total",
        "delivery": "Delivery information",
        "name": "Full name",
        "email": "Email address",
        "address": "Delivery address",
        "phone": "Phone number",
        "confirm": "Confirm order",
        "fill": "Please complete all delivery information.",
        "valid_email": "Please enter a valid email address.",
        "success": "Your order summary has been created!",
        "thanks": "Thank you for choosing Sakura Sushi 🌸",
        "order_info": "Order details",
        "quantity": "Quantity",
        "unit": "per item",
        "footer": "Japanese cuisine · Fresh ingredients · Made with love",
        "cat_desc": {
            "Starters": "Begin your meal with our Japanese starters.",
            "Sushi & Main Dishes": "Discover our maki, nigiri, sashimi and signature rolls.",
            "Desserts": "Finish your experience with a sweet treat.",
            "Drinks": "Discover refreshing Japanese drinks.",
            "Set Menus": "Generous combinations at special prices."
        },
        "cat_title": {
            "Starters": "Japanese Starters",
            "Sushi & Main Dishes": "Our Sushi & Japanese Dishes",
            "Desserts": "A Sweet Japanese Moment",
            "Drinks": "Japanese Drinks",
            "Set Menus": "Our Special Menus"
        }
    },
    "vi": {
        "tagline": "Ẩm thực Nhật Bản · Chế biến tươi mỗi ngày",
        "home": "Trang chủ",
        "starters": "Món khai vị",
        "main": "Sushi & Món chính",
        "desserts": "Tráng miệng",
        "drinks": "Đồ uống",
        "menus": "Set menu",
        "cart": "Giỏ hàng",
        "welcome": "Chào mừng đến với Sakura Sushi 🌸",
        "hero": "Khám phá nghệ thuật",
        "hero2": "ẩm thực Nhật Bản.",
        "hero_desc": "Nguyên liệu tươi ngon. Hương vị truyền thống. Một chút Nhật Bản.",
        "intro": "Khám phá các món ăn Nhật Bản đặc sắc được chế biến từ nguyên liệu tươi ngon.",
        "explore": "Khám phá thực đơn",
        "favourites": "Món được yêu thích",
        "discover": "Khám phá",
        "add": "＋ Thêm vào giỏ",
        "added": "đã được thêm vào giỏ hàng!",
        "ingredients": "Thành phần",
        "empty": "Giỏ hàng của bạn đang trống. Hãy khám phá thực đơn!",
        "return": "← Quay lại thực đơn",
        "your_cart": "Giỏ hàng của bạn",
        "review": "Kiểm tra đơn hàng trước khi xác nhận.",
        "remove": "Xóa",
        "subtotal": "Tạm tính",
        "total": "Tổng cộng",
        "delivery": "Thông tin giao hàng",
        "name": "Họ và tên",
        "email": "Địa chỉ email",
        "address": "Địa chỉ giao hàng",
        "phone": "Số điện thoại",
        "confirm": "Xác nhận đơn hàng",
        "fill": "Vui lòng điền đầy đủ thông tin giao hàng.",
        "valid_email": "Vui lòng nhập địa chỉ email hợp lệ.",
        "success": "Đơn hàng của bạn đã được tạo!",
        "thanks": "Cảm ơn bạn đã chọn Sakura Sushi 🌸",
        "order_info": "Chi tiết đơn hàng",
        "quantity": "Số lượng",
        "unit": "mỗi phần",
        "footer": "Ẩm thực Nhật Bản · Nguyên liệu tươi ngon · Tận tâm chế biến",
        "cat_desc": {
            "Starters": "Bắt đầu bữa ăn với những món khai vị Nhật Bản.",
            "Sushi & Main Dishes": "Khám phá maki, nigiri, sashimi và sushi đặc biệt.",
            "Desserts": "Kết thúc bữa ăn với những món tráng miệng ngọt ngào.",
            "Drinks": "Thưởng thức các loại đồ uống Nhật Bản tươi mát.",
            "Set Menus": "Các set ăn phong phú với mức giá hấp dẫn."
        },
        "cat_title": {
            "Starters": "Món khai vị Nhật Bản",
            "Sushi & Main Dishes": "Sushi & Các món Nhật Bản",
            "Desserts": "Món tráng miệng",
            "Drinks": "Đồ uống Nhật Bản",
            "Set Menus": "Các set menu đặc biệt"
        }
    }
}

t = T[L]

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
h1,h2,h3 {
    font-family: 'Playfair Display', serif !important;
    color: #292929 !important;
}
.hero {
    background:
    linear-gradient(90deg,rgba(255,255,255,.94),rgba(255,255,255,.45)),
    url('https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600')
    center/cover;
    padding:65px 45px;
    border-radius:18px;
    margin:20px 0 35px;
    border:1px solid #eee5e0;
}
.hero h1 {
    font-size:48px;
    line-height:1.2;
}
.hero span {color:#A52A35;}
.hero p {color:#665E5A;font-size:17px;}
.product-card {
    background:white;
    border:1px solid #EEE8E3;
    border-radius:14px;
    padding:14px;
    margin-bottom:8px;
}
.product-name {
    font-family:'Playfair Display',serif;
    font-size:21px;
    font-weight:600;
    margin:7px 0;
}
.product-description {
    color:#77716D;
    font-size:13px;
    min-height:38px;
}
.product-details {
    color:#8B817C;
    font-size:12px;
    margin-top:8px;
}
.product-price {
    color:#A52A35;
    font-size:21px;
    font-weight:700;
    margin-top:12px;
}
.stButton button {
    background:#A52A35;
    color:white;
    border:none;
    border-radius:8px;
    font-weight:600;
    min-height:40px;
}
.stButton button:hover {
    background:#81212A;
    color:white;
}
div[data-testid="stImage"] img {
    border-radius:12px;
}
.page-label {
    color:#A52A35;
    text-transform:uppercase;
    font-size:12px;
    letter-spacing:2px;
    font-weight:700;
}
.total-box {
    background:#F5E9E8;
    padding:22px;
    border-radius:12px;
    margin:20px 0;
}
hr {border-color:#E9E2DC;}
footer {
    text-align:center;
    color:#999;
    padding:30px;
}
@media(max-width:700px) {
    .hero {padding:35px 20px;}
    .hero h1 {font-size:34px;}
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# PRODUCTS
# ==========================================

# id, name, category, quantity, English description,
# Vietnamese description, English ingredients,
# Vietnamese ingredients, price, image

products = [
(1,"Chicken Gyoza","Starters","6 pieces",
"Golden Japanese pan-fried dumplings.",
"Bánh xếp Nhật Bản nhân gà áp chảo vàng giòn.",
"Chicken, cabbage, ginger, soy sauce",
"Thịt gà, bắp cải, gừng, nước tương",6.90,
"https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"),

(2,"Vegetable Gyoza","Starters","6 pieces",
"Japanese dumplings filled with vegetables.",
"Bánh xếp Nhật Bản nhân rau củ.",
"Cabbage, carrot, mushrooms, ginger",
"Bắp cải, cà rốt, nấm, gừng",5.90,
"https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600"),

(3,"Edamame","Starters","150 g",
"Lightly salted young soybeans.",
"Đậu nành Nhật luộc với một chút muối.",
"Edamame, sea salt",
"Đậu nành Nhật, muối biển",4.50,
"https://images.unsplash.com/photo-1515543904379-3d757afe72e4?w=600"),

(4,"Miso Soup","Starters","1 bowl",
"Traditional Japanese miso soup.",
"Súp miso truyền thống Nhật Bản.",
"Miso, tofu, seaweed, spring onion",
"Tương miso, đậu phụ, rong biển, hành lá",3.90,
"https://images.unsplash.com/photo-1547592180-85f173990554?w=600"),

(5,"Crispy Tempura","Starters","5 pieces",
"Crispy shrimp in tempura batter.",
"Tôm chiên bột tempura giòn.",
"Shrimp, flour, tempura sauce",
"Tôm, bột mì, nước sốt tempura",7.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(6,"Salmon Maki","Sushi & Main Dishes","8 pieces",
"The classic fresh salmon maki.",
"Maki cá hồi tươi truyền thống.",
"Salmon, sushi rice, nori seaweed",
"Cá hồi, cơm sushi, rong biển nori",6.50,
"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"),

(7,"Tuna Maki","Sushi & Main Dishes","8 pieces",
"Delicately seasoned tuna maki.",
"Maki cá ngừ được nêm nếm tinh tế.",
"Tuna, sushi rice, nori seaweed",
"Cá ngừ, cơm sushi, rong biển nori",7.00,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(8,"Avocado Maki","Sushi & Main Dishes","8 pieces",
"A creamy vegetarian maki.",
"Maki chay với bơ béo ngậy.",
"Avocado, rice, nori seaweed",
"Bơ, cơm, rong biển nori",5.50,
"https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=600"),

(9,"Salmon Nigiri","Sushi & Main Dishes","4 pieces",
"Fresh salmon slices over Japanese rice.",
"Cá hồi tươi đặt trên cơm Nhật.",
"Salmon, sushi rice",
"Cá hồi, cơm sushi",7.50,
"https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=600"),

(10,"Tuna Nigiri","Sushi & Main Dishes","4 pieces",
"Fresh tuna nigiri.",
"Nigiri cá ngừ tươi.",
"Tuna, sushi rice",
"Cá ngừ, cơm sushi",8.00,
"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"),

(11,"California Crab","Sushi & Main Dishes","8 pieces",
"A fresh and delicious California roll.",
"California roll tươi ngon.",
"Crab, avocado, cucumber, sesame",
"Thịt cua, bơ, dưa chuột, mè",8.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(12,"Salmon Avocado Roll","Sushi & Main Dishes","8 pieces",
"The perfect combination of salmon and avocado.",
"Sự kết hợp hoàn hảo giữa cá hồi và bơ.",
"Salmon, avocado, rice, sesame",
"Cá hồi, bơ, cơm, mè",9.50,
"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"),

(13,"Dragon Roll","Sushi & Main Dishes","8 pieces",
"Our signature roll with a crispy touch.",
"Cuộn sushi đặc biệt với lớp giòn hấp dẫn.",
"Shrimp, avocado, cucumber, sauce",
"Tôm, bơ, dưa chuột, nước sốt",12.90,
"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"),

(14,"Rainbow Roll","Sushi & Main Dishes","8 pieces",
"A colourful selection of fresh fish.",
"Sushi nhiều màu sắc với các loại cá tươi.",
"Salmon, tuna, avocado, crab",
"Cá hồi, cá ngừ, bơ, cua",13.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(15,"Salmon Sashimi","Sushi & Main Dishes","6 slices",
"Fresh salmon slices without rice.",
"Cá hồi tươi thái lát, không kèm cơm.",
"Fresh salmon",
"Cá hồi tươi",11.50,
"https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"),

(16,"Tuna Sashimi","Sushi & Main Dishes","6 slices",
"Delicately sliced fresh tuna.",
"Cá ngừ tươi được thái lát tinh tế.",
"Fresh tuna",
"Cá ngừ tươi",12.50,
"https://images.unsplash.com/photo-1534482421-64566f976cfa?w=600"),

(17,"Sushi Mix","Sushi & Main Dishes","16 pieces",
"An ideal assortment to discover our cuisine.",
"Set sushi tổng hợp lý tưởng để khám phá ẩm thực Nhật.",
"Salmon, tuna, maki, nigiri",
"Cá hồi, cá ngừ, maki, nigiri",18.90,
"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"),

(18,"Family Sushi Box","Sushi & Main Dishes","32 pieces",
"A generous assortment to share.",
"Hộp sushi lớn dành để chia sẻ cùng gia đình.",
"California, maki, nigiri, salmon, tuna",
"California, maki, nigiri, cá hồi, cá ngừ",34.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(19,"Mochi Ice Cream","Desserts","3 pieces",
"Small rice cakes filled with ice cream.",
"Bánh mochi Nhật nhân kem lạnh.",
"Rice dough, ice cream",
"Bột gạo, kem",5.90,
"https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"),

(20,"Matcha Cheesecake","Desserts","1 slice",
"Delicate cheesecake with Japanese matcha tea.",
"Bánh cheesecake matcha Nhật Bản.",
"Cream cheese, matcha, biscuit",
"Phô mai kem, matcha, bánh quy",6.50,
"https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600"),

(21,"Dorayaki","Desserts","2 pieces",
"Traditional Japanese pancakes.",
"Bánh dorayaki truyền thống Nhật Bản.",
"Pancake batter, red bean paste",
"Bột bánh pancake, đậu đỏ",5.50,
"https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"),

(22,"Mango Mochi","Desserts","3 pieces",
"Delicately flavoured mango mochi.",
"Bánh mochi vị xoài thơm ngon.",
"Glutinous rice, mango, cream",
"Gạo nếp, xoài, kem",6.20,
"https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600"),

(23,"Ramune Original","Drinks","200 ml",
"The famous Japanese lemonade.",
"Nước giải khát Ramune nổi tiếng của Nhật.",
"Sparkling soft drink",
"Nước ngọt có ga",3.50,
"https://images.unsplash.com/photo-1544145945-f90425340c7e?w=600"),

(24,"Matcha Latte","Drinks","300 ml",
"A creamy latte made with Japanese matcha.",
"Matcha latte béo ngậy với trà xanh Nhật Bản.",
"Matcha, milk",
"Matcha, sữa",4.90,
"https://images.unsplash.com/photo-1515823064-d6e0c04616a7?w=600"),

(25,"Japanese Green Tea","Drinks","300 ml",
"Traditional Japanese green tea.",
"Trà xanh truyền thống Nhật Bản.",
"Green tea",
"Trà xanh",3.00,
"https://images.unsplash.com/photo-1544787219-7f47ccb76574?w=600"),

(26,"Coca-Cola","Drinks","330 ml",
"A refreshing sparkling drink.",
"Nước giải khát có ga mát lạnh.",
"Sparkling soft drink",
"Nước ngọt có ga",2.90,
"https://images.unsplash.com/photo-1554866585-cd94860890b7?w=600"),

(27,"Mango Iced Tea","Drinks","300 ml",
"Refreshing iced tea with mango.",
"Trà xoài mát lạnh.",
"Tea, mango",
"Trà, xoài",3.90,
"https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600"),

(28,"Sakura Lunch","Set Menus","14 pieces + 1 drink",
"The perfect lunch combination.",
"Set ăn trưa hoàn hảo.",
"8 salmon maki, 4 nigiri, 2 gyoza, drink",
"8 maki cá hồi, 4 nigiri, 2 gyoza, đồ uống",16.90,
"https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=600"),

(29,"Sushi Lover","Set Menus","22 pieces",
"A generous selection of our classics.",
"Set sushi phong phú với những món cổ điển.",
"8 California, 8 maki, 6 nigiri",
"8 California, 8 maki, 6 nigiri",22.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600"),

(30,"Sakura Premium","Set Menus","20 pieces + dessert",
"Our premium Japanese dining experience.",
"Trải nghiệm ẩm thực Nhật Bản cao cấp.",
"8 Dragon Roll, 6 sashimi, 6 nigiri, 1 dessert",
"8 Dragon Roll, 6 sashimi, 6 nigiri, 1 món tráng miệng",29.90,
"https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=600"),

(31,"Duo Box","Set Menus","32 pieces",
"A delicious assortment to share with someone.",
"Hộp sushi phong phú dành cho hai người.",
"16 California, 8 maki, 8 nigiri",
"16 California, 8 maki, 8 nigiri",32.90,
"https://images.unsplash.com/photo-1553621042-f6e147245754?w=600")
]

# ==========================================
# SESSION STATE
# ==========================================

if "cart" not in st.session_state:
    st.session_state.cart = {}

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "order_confirmed" not in st.session_state:
    st.session_state.order_confirmed = False


def get_product(pid):
    return next(p for p in products if p[0] == pid)


def add_to_cart(pid):
    st.session_state.cart[pid] = (
        st.session_state.cart.get(pid, 0) + 1
    )
    st.session_state.order_confirmed = False


def change_quantity(pid, amount):
    quantity = st.session_state.cart.get(pid, 0) + amount
    if quantity <= 0:
        st.session_state.cart.pop(pid, None)
    else:
        st.session_state.cart[pid] = quantity
    st.session_state.order_confirmed = False


def calculate_total():
    return sum(
        get_product(pid)[8] * qty
        for pid, qty in st.session_state.cart.items()
    )


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<h1 style="font-size:34px;margin-bottom:0;">
🌸 SAKURA <span style="color:#A52A35;">SUSHI</span>
</h1>
""", unsafe_allow_html=True)

st.caption(t["tagline"])

# ==========================================
# NAVIGATION
# ==========================================

pages = [
    ("Home", "⌂", t["home"]),
    ("Starters", "🥢", t["starters"]),
    ("Sushi & Main Dishes", "🍣", t["main"]),
    ("Desserts", "🍡", t["desserts"]),
    ("Drinks", "🍵", t["drinks"]),
    ("Set Menus", "🍱", t["menus"]),
    ("Cart", "🛒", t["cart"])
]

nav = st.columns(len(pages))

for col, (page, emoji, label) in zip(nav, pages):
    with col:
        if page == "Cart":
            count = sum(st.session_state.cart.values())
            label = f"{emoji} {label} ({count})"
        else:
            label = f"{emoji} {label}"

        if st.button(label, key=f"nav_{page}", use_container_width=True):
            st.session_state.page = page
            st.rerun()

st.divider()

# ==========================================
# DISPLAY PRODUCTS
# ==========================================

def display_products(category):

    selected = [p for p in products if p[2] == category]

    for start in range(0, len(selected), 3):

        columns = st.columns(3)

        for col, product in zip(columns, selected[start:start+3]):

            pid, name, cat, pieces, desc_en, desc_vi, ing_en, ing_vi, price, img = product

            with col:

                st.image(img, use_container_width=True)

                description = desc_en if L == "en" else desc_vi
                ingredients = ing_en if L == "en" else ing_vi

                st.markdown(f"""
                <div class="product-card">
                    <div class="page-label">{cat}</div>
                    <div class="product-name">{name}</div>
                    <div class="product-description">{description}</div>
                    <div class="product-details">
                        🍣 {pieces}<br>
                        <b>{t['ingredients']}:</b> {ingredients}
                    </div>
                    <div class="product-price">{price:.2f} €</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button(
                    t["add"],
                    key=f"product_{pid}",
                    use_container_width=True
                ):
                    add_to_cart(pid)
                    st.toast(f"{name} {t['added']}")
                    st.rerun()


# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "Home":

    st.markdown(f"""
    <div class="hero">
        <h1>{t['hero']}<br>
        <span>{t['hero2']}</span></h1>
        <p>{t['hero_desc']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"## {t['welcome']}")
    st.write(t["intro"])

    st.markdown(f"### {t['explore']}")

    categories = [
        ("Starters", "🥢"),
        ("Sushi & Main Dishes", "🍣"),
        ("Desserts", "🍡"),
        ("Drinks", "🍵"),
        ("Set Menus", "🍱")
    ]

    cols = st.columns(3)

    for i, (category, emoji) in enumerate(categories):

        with cols[i % 3]:

            st.markdown(f"""
            <div class="product-card" style="padding:25px;">
                <div style="font-size:35px;">{emoji}</div>
                <h3>{t['cat_title'][category]}</h3>
                <p style="color:#777;">
                    {t['cat_desc'][category]}
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"{t['discover']} →",
                key=f"home_{category}",
                use_container_width=True
            ):
                st.session_state.page = category
                st.rerun()

    st.divider()

    st.markdown(f"## {t['favourites']}")

    featured_ids = [13, 17, 24]

    featured_cols = st.columns(3)

    for col, pid in zip(featured_cols, featured_ids):

        product = get_product(pid)

        with col:

            st.image(product[9], use_container_width=True)
            st.markdown(f"### {product[1]}")
            st.caption(product[3])
            st.markdown(f"**{product[8]:.2f} €**")

            if st.button(
                t["add"],
                key=f"featured_{pid}",
                use_container_width=True
            ):
                add_to_cart(pid)
                st.rerun()


# ==========================================
# CATEGORY PAGES
# ==========================================

elif st.session_state.page in [
    "Starters",
    "Sushi & Main Dishes",
    "Desserts",
    "Drinks",
    "Set Menus"
]:

    category = st.session_state.page

    st.markdown(
        f'<div class="page-label">SAKURA SUSHI · {category}</div>',
        unsafe_allow_html=True
    )

    st.title(t["cat_title"][category])
    st.write(t["cat_desc"][category])

    st.divider()

    display_products(category)


# ==========================================
# CART PAGE
# ==========================================

elif st.session_state.page == "Cart":

    st.markdown(
        '<div class="page-label">SAKURA SUSHI</div>',
        unsafe_allow_html=True
    )

    st.title(t["your_cart"])
    st.write(t["review"])

    if not st.session_state.cart:

        st.info(t["empty"])

        if st.button(t["return"]):
            st.session_state.page = "Home"
            st.rerun()

    else:

        for pid in list(st.session_state.cart.keys()):

            product = get_product(pid)
            quantity = st.session_state.cart[pid]

            col1, col2, col3 = st.columns([1, 3, 1])

            with col1:
                st.image(product[9], use_container_width=True)

            with col2:

                st.markdown(f"### {product[1]}")

                st.caption(
                    f"{product[3]} · {product[8]:.2f} € / {t['unit']}"
                )

                q1, q2, q3, q4 = st.columns([1, 1, 1, 2])

                with q1:
                    if st.button("−", key=f"minus_{pid}"):
                        change_quantity(pid, -1)
                        st.rerun()

                with q2:
                    st.write(f"**{quantity}**")

                with q3:
                    if st.button("+", key=f"plus_{pid}"):
                        change_quantity(pid, 1)
                        st.rerun()

                with q4:
                    if st.button(t["remove"], key=f"remove_{pid}"):
                        st.session_state.cart.pop(pid)
                        st.rerun()

            with col3:
                st.markdown(
                    f"**{product[8] * quantity:.2f} €**"
                )

            st.divider()

        total = calculate_total()

        st.markdown(f"""
        <div class="total-box">
            <div style="display:flex;justify-content:space-between;">
                <span>{t['subtotal']}</span>
                <b>{total:.2f} €</b>
            </div>
            <div style="display:flex;justify-content:space-between;
            font-size:25px;color:#A52A35;margin-top:15px;">
                <b>{t['total']}</b>
                <b>{total:.2f} €</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ==================================
        # DELIVERY INFORMATION
        # ==================================

        st.markdown(f"## {t['delivery']}")

        name = st.text_input(t["name"], key="customer_name")
        email = st.text_input(t["email"], key="customer_email")
        phone = st.text_input(t["phone"], key="customer_phone")
        address = st.text_area(t["address"], key="customer_address")

        if st.button(
            t["confirm"],
            use_container_width=True
        ):

            if not name or not email or not phone or not address:
                st.error(t["fill"])

            elif "@" not in email:
                st.error(t["valid_email"])

            else:
                st.session_state.order_confirmed = True
                st.rerun()

        # ==================================
        # ORDER CONFIRMATION
        # ==================================

        if st.session_state.order_confirmed:

            st.success(t["success"])

            st.markdown(f"## {t['thanks']}")
            st.markdown(f"### {t['order_info']}")

            st.write(f"**{t['name']}:** {name}")
            st.write(f"**{t['email']}:** {email}")
            st.write(f"**{t['phone']}:** {phone}")
            st.write(f"**{t['address']}:** {address}")

            for pid, qty in st.session_state.cart.items():
                product = get_product(pid)
                st.write(
                    f"- {product[1]} × {qty} = "
                    f"{product[8] * qty:.2f} €"
                )

            st.markdown(f"### {t['total']}: {total:.2f} €")

            st.info(
                "Demo mode: this confirmation is displayed locally. "
                "No payment is processed and no order is sent to the restaurant."
            )

            if st.button("New order" if L == "en" else "Đặt đơn mới"):
                st.session_state.cart = {}
                st.session_state.order_confirmed = False
                st.session_state.page = "Home"
                st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(f"""
<div style="text-align:center;padding:25px;color:#999;">
    <h3>🌸 SAKURA SUSHI</h3>
    <p>{t['footer']}</p>
    <p>© 2026 Sakura Sushi</p>
</div>
""", unsafe_allow_html=True)
