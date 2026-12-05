st.markdown("""
<style>

/* Images des plats */
div[data-testid="stImage"] {
    height: 230px;
    overflow: hidden;
    border-radius: 12px;
}

div[data-testid="stImage"] img {
    width: 100%;
    height: 230px;
    object-fit: cover;
    border-radius: 12px;
}

/* Adaptation mobile */
@media (max-width: 768px) {
    div[data-testid="stImage"],
    div[data-testid="stImage"] img {
        height: 180px;
    }
}

</style>
""", unsafe_allow_html=True)
