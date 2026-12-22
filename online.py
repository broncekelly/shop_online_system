

from flask import Flask, render_template,request,redirect
import sqlite3

app = Flask(__name__)


# Database connection
def get_db_connection():
    conn = sqlite3.connect("online_shop.db")
    conn.row_factory = sqlite3.Row
    return conn


# Home page
@app.route("/")
def home():
    return render_template("home.html")


# Add product
@app.route("/product", methods=["GET", "POST"])
def product():

    if request.method == "POST":

        name = request.form["name"]
        description = request.form["description"]
        price = request.form["price"]
        stock = request.form["stock"]

        conn = get_db_connection()

        conn.execute(
            """
            INSERT INTO products (name, description, price, stock)
            VALUES (?, ?, ?, ?)
            """,
            (name, description, price, stock)
        )

        conn.commit()
        conn.close()

        return "Product added successfully!"

    return render_template("add_product.html")

@app.route("/view")
def view_product():
    conn = get_db_connection()
    product = conn.execute("""
        SELECT * FROM products
        """
    ).fetchall()
    conn.close()
    return render_template("view_products.html" ,products = product)
@app.route("/edit_product/<int:id>" , methods = ["GET" , "POST"])
def edit_product(id):
    conn= get_db_connection()
    name = request.form["name"]
    description = request.form["description"]
    price = request.form["price"]
    stock = request.form["stock"]

    conn.execute(
            """
            UPDATE products
            SET name = ?, description = ?, price = ?, stock = ?
            WHERE id = ?
            """,
            (name, description, price, stock, id)
        )
    conn.commit()
    conn.close()

    return redirect("/view")

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template("edit_product.html", product=product)
@app.route("/delete_product/<int:id>", methods=["POST"])
def delete_product(id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM products WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/view")
@app.route("/add_to_cart/<int:product_id>", methods=["POST"])
def add_to_cart(product_id):

    conn = get_db_connection()

    conn.execute(
        """
        INSERT INTO cart (product_id, quantity)
        VALUES (?, ?)
        """,
        (product_id, 1)
    )

    conn.commit()
    conn.close()

    return "Product added to cart successfully!"
@app.route("/cart")
def view_cart():

    conn = get_db_connection()

    cart_items = conn.execute("""
        SELECT
            cart.id,
            products.name,
            products.price,
            cart.quantity,
            (products.price * cart.quantity) AS subtotal
        FROM cart
        JOIN products ON cart.product_id = products.id
    """).fetchall()

    conn.close()

    total = sum(item["subtotal"] for item in cart_items)

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )
@app.route("/remove_from_cart/<int:id>", methods=["POST"])
def remove_from_cart(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM cart WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/cart")



if __name__ == "__main__":
    app.run(debug=True)
