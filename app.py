
:root {
    --background: #FFFDF9;
    --dark: #211B19;
    --muted: #625955;
    --red: #9E2635;
    --red-dark: #741B28;
    --border: #E5D8D2;
    --pink: #F8E9E8;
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

p, label, .stMarkdown, .stCaption {
    color: var(--dark);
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
        linear-gradient(90deg, rgba(255,255,255,.96), rgba(255,255,255,.68)),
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
    color: #403936;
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
    background: #FFFFFF;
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
    color: var(--dark);
}

.product-description {
    font-size: 13px;
    color: #625955;
    min-height: 38px;
    line-height: 1.5;
}

.product-info {
    font-size: 12px;
    color: #625955;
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

/* Main buttons */
.stButton button {
    background: var(--red);
    color: #FFFFFF !important;
    border: 1px solid var(--red);
    border-radius: 8px;
    min-height: 42px;
    font-weight: 700;
}

.stButton button:hover {
    background: var(--red-dark);
    border-color: var(--red-dark);
    color: #FFFFFF !important;
}

/* Cart and information boxes */
.total-box {
    background: #F7E5E4;
    color: var(--dark);
    padding: 22px;
    border-radius: 12px;
    margin: 20px 0;
    border: 1px solid #E8C9C8;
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
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 15px;
}

.chatbot-intro {
    background: #F7E5E4;
    color: #382522;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 15px;
}

/* More visible form fields */
.stTextInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #211B19 !important;
    border: 1px solid #B9A6A0 !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--red) !important;
    box-shadow: 0 0 0 1px var(--red) !important;
}

/* Floating chatbot button */
div[data-testid="stPopover"] {
    position: fixed !important;
    right: 26px !important;
    bottom: 24px !important;
    z-index: 999999 !important;
}

div[data-testid="stPopover"] > button {
    width: 66px !important;
    height: 66px !important;
    min-width: 66px !important;
    min-height: 66px !important;
    border-radius: 50% !important;
    background: #9E2635 !important;
    color: #FFFFFF !important;
    border: 3px solid #FFFFFF !important;
    box-shadow: 0 5px 18px rgba(50, 20, 20, 0.30) !important;
    font-size: 27px !important;
    font-weight: 700 !important;
    padding: 0 !important;
}

div[data-testid="stPopover"] > button:hover {
    background: #741B28 !important;
    transform: scale(1.06);
}

/* Chat window */
div[data-testid="stPopoverBody"] {
    background: #FFFDF9 !important;
    border: 1px solid #E5D8D2 !important;
    border-radius: 16px !important;
    box-shadow: 0 8px 30px rgba(0,0,0,0.18) !important;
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

    div[data-testid="stPopover"] {
        right: 16px !important;
        bottom: 16px !important;
    }
}
