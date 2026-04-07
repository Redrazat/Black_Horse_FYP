from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import uuid
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "blackhorse_secret_key"
DB_NAME = "database.db"

products = [{'id': 1, 'name': 'Adidas Campus Brown', 'brand': 'Adidas', 'gender': 'Male', 'category': 'Sneakers', 'price': 3675, 'images': ['product_images/product_1_1.jpg', 'product_images/product_1_2.jpg'], 'description': 'Adidas Campus Brown by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 2, 'name': 'Adidas Campus BW', 'brand': 'Adidas', 'gender': 'Male', 'category': 'Sneakers', 'price': 3850, 'images': ['product_images/product_2_1.jpg', 'product_images/product_2_2.jpg'], 'description': 'Adidas Campus BW by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 3, 'name': 'Adidas Campus Grey', 'brand': 'Adidas', 'gender': 'Male', 'category': 'Sneakers', 'price': 4025, 'images': ['product_images/product_3_1.jpg', 'product_images/product_3_2.jpg'], 'description': 'Adidas Campus Grey by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 4, 'name': 'Adidas Campus OG', 'brand': 'Adidas', 'gender': 'Male', 'category': 'Sneakers', 'price': 4200, 'images': ['product_images/product_4_1.jpg', 'product_images/product_4_2.jpg'], 'description': 'Adidas Campus OG by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 5, 'name': 'Adidas Samba brown (girls)', 'brand': 'Adidas', 'gender': 'Female', 'category': 'Sneakers', 'price': 4375, 'images': ['product_images/product_5_1.png', 'product_images/product_5_2.jpg'], 'description': 'Adidas Samba brown (girls) by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 6, 'name': 'Adidas Samba Cheetah (girls)', 'brand': 'Adidas', 'gender': 'Female', 'category': 'Sneakers', 'price': 4550, 'images': ['product_images/product_6_1.jpg', 'product_images/product_6_2.jpg'], 'description': 'Adidas Samba Cheetah (girls) by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 7, 'name': 'Adidas samba hello kitty (girls)', 'brand': 'Adidas', 'gender': 'Female', 'category': 'Sneakers', 'price': 4725, 'images': ['product_images/product_7_1.jpg', 'product_images/product_7_2.jpg'], 'description': 'Adidas samba hello kitty (girls) by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 8, 'name': 'Adidas Samba mexico (girls)', 'brand': 'Adidas', 'gender': 'Female', 'category': 'Sneakers', 'price': 4900, 'images': ['product_images/product_8_1.jpg', 'product_images/product_8_2.jpg'], 'description': 'Adidas Samba mexico (girls) by Adidas with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 15, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 9, 'name': 'AF-1 floral unisex', 'brand': 'Nike', 'gender': 'Unisex', 'category': 'Sneakers', 'price': 5075, 'images': ['product_images/product_9_1.jpg', 'product_images/product_9_2.jpg'], 'description': 'AF-1 floral unisex by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 10, 'name': 'Af-1 valentine (girls)', 'brand': 'Nike', 'gender': 'Female', 'category': 'Sneakers', 'price': 5250, 'images': ['product_images/product_10_1.jpg', 'product_images/product_10_2.jpg'], 'description': 'Af-1 valentine (girls) by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 11, 'name': 'AF-1 x LV', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 5425, 'images': ['product_images/product_11_1.jpg', 'product_images/product_11_2.jpg'], 'description': 'AF-1 x LV by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 12, 'name': 'asics runner', 'brand': 'Asics', 'gender': 'Male', 'category': 'Sneakers', 'price': 5600, 'images': ['product_images/product_12_1.jpg', 'product_images/product_12_2.jpg'], 'description': 'asics runner by Asics with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 13, 'name': 'buckle loafer', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Formal', 'price': 5775, 'images': ['product_images/product_13_1.jpg', 'product_images/product_13_2.jpg'], 'description': 'buckle loafer by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 14, 'name': 'Chelsea boot shower', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Boots', 'price': 5950, 'images': ['product_images/product_14_1.jpg', 'product_images/product_14_2.jpg'], 'description': 'Chelsea boot shower by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 15, 'name': 'Converse High', 'brand': 'Converse', 'gender': 'Male', 'category': 'Sneakers', 'price': 6125, 'images': ['product_images/product_15_1.jpg', 'product_images/product_15_2.jpg'], 'description': 'Converse High by Converse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 15, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 16, 'name': 'Converse Og', 'brand': 'Converse', 'gender': 'Male', 'category': 'Sneakers', 'price': 6300, 'images': ['product_images/product_16_1.jpg', 'product_images/product_16_2.jpg'], 'description': 'Converse Og by Converse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 17, 'name': 'Dr.Martin', 'brand': 'Dr. Martin', 'gender': 'Male', 'category': 'Boots', 'price': 6475, 'images': ['product_images/product_17_1.jpg', 'product_images/product_17_2.jpg'], 'description': 'Dr.Martin by Dr. Martin with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 18, 'name': 'Dr.Martin Half', 'brand': 'Dr. Martin', 'gender': 'Male', 'category': 'Boots', 'price': 6650, 'images': ['product_images/product_18_1.jpg', 'product_images/product_18_2.jpg'], 'description': 'Dr.Martin Half by Dr. Martin with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 19, 'name': 'formal loafer', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Formal', 'price': 3625, 'images': ['product_images/product_19_1.jpg', 'product_images/product_19_2.jpg'], 'description': 'formal loafer by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 20, 'name': 'formal loafer tan', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Formal', 'price': 3800, 'images': ['product_images/product_20_1.jpg', 'product_images/product_20_2.jpg'], 'description': 'formal loafer tan by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 21, 'name': 'Jordan 1 High Reverse mocha', 'brand': 'Jordan', 'gender': 'Male', 'category': 'Sneakers', 'price': 3975, 'images': ['product_images/product_21_1.jpg', 'product_images/product_21_2.jpg'], 'description': 'Jordan 1 High Reverse mocha by Jordan with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 22, 'name': 'Jordan 4 Black Cat', 'brand': 'Jordan', 'gender': 'Male', 'category': 'Sneakers', 'price': 4150, 'images': ['product_images/product_22_1.jpg', 'product_images/product_22_2.jpg'], 'description': 'Jordan 4 Black Cat by Jordan with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 15, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 23, 'name': 'Jordan 4 metallic', 'brand': 'Jordan', 'gender': 'Male', 'category': 'Sneakers', 'price': 4325, 'images': ['product_images/product_23_1.jpg', 'product_images/product_23_2.jpg'], 'description': 'Jordan 4 metallic by Jordan with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 24, 'name': 'New Balance 550', 'brand': 'New Balance', 'gender': 'Male', 'category': 'Sneakers', 'price': 4500, 'images': ['product_images/product_24_1.jpg', 'product_images/product_24_2.jpg'], 'description': 'New Balance 550 by New Balance with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 25, 'name': 'Nike AF-1 Gold', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 4675, 'images': ['product_images/product_25_1.jpg', 'product_images/product_25_2.jpg'], 'description': 'Nike AF-1 Gold by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 26, 'name': 'Nike P-6000', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 4850, 'images': ['product_images/product_26_1.jpg', 'product_images/product_26_2.jpg'], 'description': 'Nike P-6000 by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 27, 'name': 'Nike runner', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 5025, 'images': ['product_images/product_27_1.jpg', 'product_images/product_27_2.jpg'], 'description': 'Nike runner by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 28, 'name': 'Nike SB dunk', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 5200, 'images': ['product_images/product_28_1.jpg', 'product_images/product_28_2.jpg'], 'description': 'Nike SB dunk by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 29, 'name': 'Nike SB dunk OG red', 'brand': 'Nike', 'gender': 'Male', 'category': 'Sneakers', 'price': 5375, 'images': ['product_images/product_29_1.jpg', 'product_images/product_29_2.jpg'], 'description': 'Nike SB dunk OG red by Nike with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 15, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 30, 'name': 'Party shoes', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Party', 'price': 5550, 'images': ['product_images/product_30_1.jpg', 'product_images/product_30_2.jpg'], 'description': 'Party shoes by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 31, 'name': 'penny loafer', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Formal', 'price': 5725, 'images': ['product_images/product_31_1.jpg', 'product_images/product_31_2.jpg'], 'description': 'penny loafer by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 10, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 32, 'name': 'Puma (girls)', 'brand': 'Puma', 'gender': 'Female', 'category': 'Sneakers', 'price': 5900, 'images': ['product_images/product_32_1.png', 'product_images/product_32_2.jpg'], 'description': 'Puma (girls) by Puma with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['36', '37', '38', '39', '40']}, {'id': 33, 'name': 'summer half cut loafer', 'brand': 'Black Horse', 'gender': 'Male', 'category': 'Formal', 'price': 6075, 'images': ['product_images/product_33_1.jpg', 'product_images/product_33_2.jpg'], 'description': 'summer half cut loafer by Black Horse with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 34, 'name': 'Timberland', 'brand': 'Timberland', 'gender': 'Male', 'category': 'Boots', 'price': 6250, 'images': ['product_images/product_34_1.jpg', 'product_images/product_34_2.jpg'], 'description': 'Timberland by Timberland with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}, {'id': 35, 'name': 'VANS Og', 'brand': 'Vans', 'gender': 'Male', 'category': 'Sneakers', 'price': 6425, 'images': ['product_images/product_35_1.jpg', 'product_images/product_35_2.jpg'], 'description': 'VANS Og by Vans with clean style and comfortable everyday wear.', 'stock': 5, 'discount': 0, 'sizes': ['39', '40', '41', '42', '43']}]
genders = ["All", "Male", "Female", "Unisex"]


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def ensure_column(conn, table, column_name, column_def):
    rows = conn.execute(f"PRAGMA table_info({table})").fetchall()
    names = [row[1] for row in rows]
    if column_name not in names:
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {column_name} {column_def}")
        conn.commit()


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            order_code TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            customer_address TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            total_amount INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            size TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price INTEGER NOT NULL,
            item_total INTEGER NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS product_settings (
            product_id INTEGER PRIMARY KEY,
            stock INTEGER NOT NULL DEFAULT 5,
            discount INTEGER NOT NULL DEFAULT 0,
            sizes TEXT NOT NULL DEFAULT '39,40,41,42,43'
        )
    """)
    ensure_column(conn, "users", "is_verified", "INTEGER DEFAULT 0")
    ensure_column(conn, "users", "is_active", "INTEGER DEFAULT 1")
    ensure_column(conn, "users", "created_at", "TEXT")
    conn.execute("UPDATE users SET created_at = datetime('now') WHERE created_at IS NULL OR created_at = ''")
    for product in products:
        stock = product.get("stock", 5)
        discount = product.get("discount", 0)
        sizes = ",".join(product.get("sizes", ["39", "40", "41", "42", "43"]))
        conn.execute(
            "INSERT OR IGNORE INTO product_settings (product_id, stock, discount, sizes) VALUES (?, ?, ?, ?)",
            (product["id"], stock, discount, sizes)
        )
    conn.commit()
    conn.close()


init_db()


def send_email_log(email, subject, body):
    with open("sent_emails.log", "a", encoding="utf-8") as file:
        file.write(f"TO: {email}\n")
        file.write(f"SUBJECT: {subject}\n")
        file.write(f"{body}\n")
        file.write("---\n")


def get_product_settings_map():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM product_settings").fetchall()
    conn.close()
    data = {}
    for row in rows:
        data[row["product_id"]] = row
    return data


def get_all_products():
    settings_map = get_product_settings_map()
    items = []
    for product in products:
        item = dict(product)
        row = settings_map.get(product["id"])
        if row:
            item["stock"] = row["stock"]
            item["discount"] = row["discount"]
            sizes_text = row["sizes"] or ""
            item["sizes"] = [size.strip() for size in sizes_text.split(",") if size.strip()]
        else:
            item["stock"] = product.get("stock", 5)
            item["discount"] = product.get("discount", 0)
            item["sizes"] = product.get("sizes", ["39", "40", "41", "42", "43"])
        if item["discount"] > 0:
            item["final_price"] = int(item["price"] - (item["price"] * item["discount"] / 100))
        else:
            item["final_price"] = item["price"]
        items.append(item)
    return items


def get_product_by_id(product_id):
    for product in get_all_products():
        if product["id"] == product_id:
            return product
    return None


def get_cart_count():
    count = 0
    for item in session.get("cart", {}).values():
        count += item.get("quantity", 0)
    return count


@app.context_processor
def inject_data():
    return {"cart_count": get_cart_count()}


@app.route("/")
def home():
    all_products = get_all_products()
    search = request.args.get("search", "").strip().lower()
    gender = request.args.get("gender", "All")
    filtered_products = []
    for product in all_products:
        search_match = search == "" or search in product["name"].lower() or search in product["brand"].lower() or search in product["category"].lower()
        gender_match = gender == "All" or product["gender"] == gender
        if search_match and gender_match:
            filtered_products.append(product)
    return render_template("home.html", products=filtered_products, genders=genders, selected_gender=gender, search=search)


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = get_product_by_id(product_id)
    if product is None:
        flash("Product not found.", "error")
        return redirect(url_for("home"))
    related_products = []
    for item in get_all_products():
        if item["id"] != product["id"] and item["brand"] == product["brand"]:
            related_products.append(item)
    return render_template("product.html", product=product, related_products=related_products[:4])


@app.route("/add_to_cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):
    product = get_product_by_id(product_id)
    if product is None:
        flash("Product not found.", "error")
        return redirect(url_for("home"))
    size = request.form.get("size", product["sizes"][0] if product["sizes"] else "41")
    quantity = int(request.form.get("quantity", "1"))
    if quantity < 1:
        quantity = 1
    if quantity > 5:
        quantity = 5
    if quantity > product["stock"]:
        quantity = product["stock"]
    if quantity < 1:
        flash("This product is out of stock.", "error")
        return redirect(url_for("product_detail", product_id=product_id))
    if "cart" not in session:
        session["cart"] = {}
    cart = session["cart"]
    key = str(product_id)
    cart[key] = {"quantity": quantity, "size": size}
    session["cart"] = cart
    flash("Added to cart successfully.", "success")
    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    cart_items = []
    total_price = 0
    for key, cart_data in session.get("cart", {}).items():
        product = get_product_by_id(int(key))
        if product:
            quantity = cart_data.get("quantity", 1)
            size = cart_data.get("size", product["sizes"][0] if product["sizes"] else "41")
            if quantity > product["stock"]:
                quantity = product["stock"]
            item_total = product["final_price"] * quantity
            total_price += item_total
            cart_items.append({
                "id": product["id"],
                "name": product["name"],
                "brand": product["brand"],
                "image": product["images"][0],
                "price": product["price"],
                "final_price": product["final_price"],
                "discount": product["discount"],
                "quantity": quantity,
                "size": size,
                "item_total": item_total
            })
    return render_template("cart.html", cart_items=cart_items, total_price=total_price)


@app.route("/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):
    cart = session.get("cart", {})
    key = str(product_id)
    if key in cart:
        del cart[key]
        session["cart"] = cart
    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    if "user_id" not in session:
        flash("Please login before checkout.", "error")
        return redirect(url_for("login"))
    cart_items = []
    total_price = 0
    for key, cart_data in session.get("cart", {}).items():
        product = get_product_by_id(int(key))
        if product:
            quantity = cart_data.get("quantity", 1)
            if quantity > product["stock"]:
                quantity = product["stock"]
            size = cart_data.get("size", product["sizes"][0] if product["sizes"] else "41")
            item_total = product["final_price"] * quantity
            total_price += item_total
            cart_items.append({"id": product["id"], "name": product["name"], "price": product["final_price"], "quantity": quantity, "size": size, "item_total": item_total})
    if not cart_items:
        flash("Your cart is empty.", "error")
        return redirect(url_for("cart"))
    if request.method == "POST":
        customer_name = request.form.get("customer_name", "").strip()
        customer_phone = request.form.get("customer_phone", "").strip()
        customer_address = request.form.get("customer_address", "").strip()
        payment_method = request.form.get("payment_method", "Cash on Delivery")
        if customer_name == "" or customer_phone == "" or customer_address == "":
            flash("Please fill all checkout fields.", "error")
            return redirect(url_for("checkout"))
        order_code = f"BH-{uuid.uuid4().hex[:8].upper()}"
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO orders (user_id, order_code, customer_name, customer_phone, customer_address, payment_method, total_amount) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (session["user_id"], order_code, customer_name, customer_phone, customer_address, payment_method, total_price)
        )
        order_id = cur.lastrowid
        for item in cart_items:
            cur.execute(
                "INSERT INTO order_items (order_id, product_name, size, quantity, price, item_total) VALUES (?, ?, ?, ?, ?, ?)",
                (order_id, item["name"], item["size"], item["quantity"], item["price"], item["item_total"])
            )
            cur.execute("UPDATE product_settings SET stock = CASE WHEN stock - ? < 0 THEN 0 ELSE stock - ? END WHERE product_id = ?", (item["quantity"], item["quantity"], item["id"]))
        user = conn.execute("SELECT * FROM users WHERE user_id = ?", (session["user_id"],)).fetchone()
        conn.commit()
        conn.close()
        if user:
            send_email_log(user["email"], "Black Horse Order Confirmation", f"Thank you for your order. Your order code is {order_code} and total amount is Rs. {total_price}.")
        session["cart"] = {}
        session["last_order_code"] = order_code
        session["last_order_total"] = total_price
        flash("Order placed successfully.", "success")
        return redirect(url_for("thank_you"))
    return render_template("checkout.html", cart_items=cart_items, total_price=total_price)


@app.route("/thank-you")
def thank_you():
    order_code = session.get("last_order_code")
    total = session.get("last_order_total")
    if not order_code:
        return redirect(url_for("home"))
    return render_template("thank_you.html", order_code=order_code, total=total)


@app.route("/orders")
def orders():
    if "user_id" not in session:
        flash("Please login to view your orders.", "error")
        return redirect(url_for("login"))
    conn = get_db_connection()
    order_rows = conn.execute("SELECT * FROM orders WHERE user_id = ? ORDER BY order_id DESC", (session["user_id"],)).fetchall()
    orders_data = []
    for order in order_rows:
        items = conn.execute("SELECT * FROM order_items WHERE order_id = ?", (order["order_id"],)).fetchall()
        orders_data.append({"order": order, "items": items})
    conn.close()
    return render_template("orders.html", orders_data=orders_data)


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "").strip()
        if full_name == "" or email == "" or password == "":
            flash("Please fill all fields.", "error")
            return redirect(url_for("signup"))
        password_hash = generate_password_hash(password)
        try:
            conn = get_db_connection()
            conn.execute("INSERT INTO users (full_name, email, password_hash, is_verified, is_active, created_at) VALUES (?, ?, ?, ?, ?, datetime('now'))", (full_name, email, password_hash, 0, 1))
            conn.commit()
            conn.close()
            send_email_log(email, "Welcome to Black Horse", "Your account has been created successfully. Please wait for admin verification before login.")
            flash("Account created successfully. Please wait for admin verification.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("This email is already registered.", "error")
            return redirect(url_for("signup"))
    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "").strip()
        if email == "admin@blackhorse.com" and password == "admin123":
            session.clear()
            session["is_admin"] = True
            session["full_name"] = "Admin"
            flash("Admin login successful.", "success")
            return redirect(url_for("admin_dashboard"))
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()
        if user and check_password_hash(user["password_hash"], password):
            if user["is_active"] == 0:
                flash("Your account is inactive.", "error")
                return redirect(url_for("login"))
            if user["is_verified"] == 0:
                flash("Your account is not verified yet.", "error")
                return redirect(url_for("login"))
            session.clear()
            session["user_id"] = user["user_id"]
            session["full_name"] = user["full_name"]
            flash("Login successful.", "success")
            return redirect(url_for("home"))
        flash("Invalid email or password.", "error")
        return redirect(url_for("login"))
    return render_template("login.html")


@app.route("/admin")
def admin_dashboard():
    if "is_admin" not in session or not session["is_admin"]:
        return redirect(url_for("login"))

    conn = get_db_connection()

    try:
        users = conn.execute("""
            SELECT * FROM users
            ORDER BY user_id DESC
        """).fetchall()

        orders = conn.execute("""
            SELECT * FROM orders
            ORDER BY order_id DESC
        """).fetchall()

        products = get_all_products()

    finally:
        conn.close()

    return render_template(
        "admin.html",
        users=users,
        orders=orders,
        products=products
    )

@app.route("/admin/user/<int:user_id>/verify")
def verify_user(user_id):
    if not session.get("is_admin"):
        return redirect(url_for("login"))
    conn = get_db_connection()
    conn.execute("UPDATE users SET is_verified = 1 WHERE user_id = ?", (user_id,))
    user = conn.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)).fetchone()
    conn.commit()
    conn.close()
    if user:
        send_email_log(user["email"], "Black Horse Account Verified", "Your account has been verified. You can now login and shop.")
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/user/<int:user_id>/toggle")
def toggle_user(user_id):
    if not session.get("is_admin"):
        return redirect(url_for("login"))
    conn = get_db_connection()
    row = conn.execute("SELECT is_active FROM users WHERE user_id = ?", (user_id,)).fetchone()
    if row:
        new_value = 0 if row["is_active"] == 1 else 1
        conn.execute("UPDATE users SET is_active = ? WHERE user_id = ?", (new_value, user_id))
        conn.commit()
    conn.close()
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/product/<int:product_id>", methods=["POST"])
def update_product(product_id):
    if not session.get("is_admin"):
        return redirect(url_for("login"))
    stock = request.form.get("stock", "5").strip()
    discount = request.form.get("discount", "0").strip()
    sizes = request.form.get("sizes", "39,40,41,42,43").strip()
    try:
        stock_value = int(stock)
    except:
        stock_value = 5
    try:
        discount_value = int(discount)
    except:
        discount_value = 0
    if stock_value < 0:
        stock_value = 0
    if discount_value < 0:
        discount_value = 0
    if discount_value > 90:
        discount_value = 90
    if sizes == "":
        sizes = "39,40,41,42,43"
    conn = get_db_connection()
    conn.execute("UPDATE product_settings SET stock = ?, discount = ?, sizes = ? WHERE product_id = ?", (stock_value, discount_value, sizes, product_id))
    conn.commit()
    conn.close()
    flash("Product updated successfully.", "success")
    return redirect(url_for("admin_dashboard"))


@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.", "success")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
