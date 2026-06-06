import streamlit as st

st.set_page_config(
    page_title="Food Paradise",
    page_icon="🍔",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #ff9966, #ff5e62);
}

.title {
    text-align: center;
    color: white;
    font-size: 60px;
    font-weight: bold;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from {text-shadow: 0 0 10px #fff;}
    to {text-shadow: 0 0 30px yellow;}
}

.food-card {
    background-color: white;
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.3);
    transition: 0.3s;
}

.food-card:hover {
    transform: scale(1.05);
}

.price {
    color: green;
    font-size: 24px;
    font-weight: bold;
}

.section-title {
    color: white;
    font-size: 35px;
    font-weight: bold;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🍽️ Food Paradise</div>',
            unsafe_allow_html=True)

st.markdown(
    "<h3 style='text-align:center;color:white;'>Order Delicious Food Online</h3>",
    unsafe_allow_html=True
)

st.write("")

# Initialize cart
if "cart" not in st.session_state:
    st.session_state.cart = []

# Sidebar
st.sidebar.title("🍴 Food Categories")

category = st.sidebar.radio(
    "Choose Food Type",
    ["Fast Food", "Desi Food", "Pizza", "Drinks"]
)

# Food Data
foods = {
    "Fast Food": [
        ("🍔 Zinger Burger", 550),
        ("🍟 French Fries", 250),
        ("🌭 Hot Dog", 400)
    ],
    "Desi Food": [
        ("🍛 Chicken Biryani", 450),
        ("🍗 Chicken Karahi", 1200),
        ("🥘 Nihari", 700)
    ],
    "Pizza": [
        ("🍕 Fajita Pizza", 1200),
        ("🍕 Pepperoni Pizza", 1500),
        ("🍕 Cheese Lover Pizza", 1300)
    ],
    "Drinks": [
        ("🥤 Coca Cola", 120),
        ("🧃 Mango Juice", 180),
        ("☕ Coffee", 250)
    ]
}

st.markdown(
    f'<div class="section-title">{category}</div>',
    unsafe_allow_html=True
)

cols = st.columns(3)

for i, (food, price) in enumerate(foods[category]):
    with cols[i % 3]:
        st.markdown(
            f"""
            <div class="food-card">
                <h2>{food}</h2>
                <p class="price">Rs. {price}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(f"🛒 Order {food}", key=food):
            st.session_state.cart.append((food, price))
            st.success(f"{food} Added to Cart!")

st.write("---")

# Cart Section
st.header("🛍️ Your Cart")

if st.session_state.cart:

    total = 0

    for item, price in st.session_state.cart:
        st.write(f"✅ {item} - Rs. {price}")
        total += price

    st.success(f"💰 Total Bill: Rs. {total}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🚚 Place Order"):
            st.balloons()
            st.success("Your Order Has Been Placed Successfully!")

    with col2:
        if st.button("❌ Clear Cart"):
            st.session_state.cart = []
            st.rerun()

else:
    st.info("No items in cart.")

st.write("---")

st.markdown(
    """
    <h4 style='text-align:center;color:white;'>
    ⭐ Fresh Food • Fast Delivery • Best Taste ⭐
    </h4>
    """,
    unsafe_allow_html=True
)