import streamlit as st

# -----------------------------
# App Title
# -----------------------------
st.title("🌶️ Masala Ordering App")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("User Info")
name = st.sidebar.text_input("Enter your name")

# Initialize cart
if "cart" not in st.session_state:
    st.session_state.cart = []

# -----------------------------
# Masala Data
# -----------------------------
masala_menu = {
    "Chicken Masala": 120,
    "Mutton Masala": 180,
    "Garam Masala": 90,
    "Sambar Powder": 70,
    "Rasam Powder": 60
}

# -----------------------------
# Layout Columns
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Select Masala")
    masala = st.selectbox("Choose Masala", list(masala_menu.keys()))
    
    quantity = st.number_input("Quantity", min_value=1, max_value=10, value=1)
    
    spice_level = st.slider("Spice Level 🌶️", 1, 5, 3)

with col2:
    st.subheader("Customization")
    
    packaging = st.radio("Packaging Type", ["Standard", "Premium", "Gift Pack"])
    
    extras = st.multiselect(
        "Add Extras",
        ["Dry Fruits Mix (+50)", "Organic Certified (+30)", "Extra Spicy (+20)"]
    )
    
    gift_wrap = st.checkbox("Add Gift Wrap (+40)")

# -----------------------------
# Price Calculation
# -----------------------------
base_price = masala_menu[masala] * quantity

extra_cost = 0
for item in extras:
    if "50" in item:
        extra_cost += 50
    elif "30" in item:
        extra_cost += 30
    elif "20" in item:
        extra_cost += 20

if gift_wrap:
    extra_cost += 40

total_price = base_price + extra_cost

# -----------------------------
# Add to Cart
# -----------------------------
if st.button("Add to Cart 🛒"):
    order = {
        "masala": masala,
        "quantity": quantity,
        "spice": spice_level,
        "packaging": packaging,
        "extras": extras,
        "gift_wrap": gift_wrap,
        "price": total_price
    }
    st.session_state.cart.append(order)
    st.success("Item added to cart!")

# -----------------------------
# Cart Section
# -----------------------------
st.header("🛍️ Your Cart")

if len(st.session_state.cart) == 0:
    st.warning("Cart is empty!")
else:
    grand_total = 0
    
    for i, item in enumerate(st.session_state.cart):
        with st.expander(f"{item['masala']} x {item['quantity']}"):
            st.write(f"Spice Level: {item['spice']}")
            st.write(f"Packaging: {item['packaging']}")
            st.write(f"Extras: {item['extras']}")
            st.write(f"Gift Wrap: {item['gift_wrap']}")
            st.write(f"Price: ₹{item['price']}")
        
        grand_total += item["price"]

    st.subheader(f"Total Amount: ₹{grand_total}")

# -----------------------------
# Place Order
# -----------------------------
if st.button("Place Order ✅"):
    if name == "":
        st.error("Please enter your name!")
    elif len(st.session_state.cart) == 0:
        st.error("Your cart is empty!")
    else:
        st.success(f"🎉 Order placed successfully by {name}!")
        st.session_state.cart = []