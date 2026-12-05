
/* PRODUCT IMAGE LAYOUT */

div[data-testid="stImage"] {
    width: 100%;
    height: 230px;
    overflow: hidden;
    border-radius: 14px;
    margin-bottom: 10px;
}

div[data-testid="stImage"] img {
    width: 100%;
    height: 230px;
    object-fit: cover;
    object-position: center;
    border-radius: 14px;
}

/* PRODUCT CARDS */

.product-card {
    background: white;
    border: 1px solid #EEE8E3;
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 12px;
    min-height: 205px;
}

/* RESPONSIVE IMAGES */

@media(max-width: 700px) {
    div[data-testid="stImage"],
    div[data-testid="stImage"] img {
        height: 180px;
    }
}
