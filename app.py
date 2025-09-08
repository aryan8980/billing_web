from flask import Flask, render_template, request, redirect, url_for, flash
from bson.objectid import ObjectId
from datetime import datetime
from db import get_db

app = Flask(__name__)
app.secret_key = "aryan"

db = get_db()

@app.route("/")
def index():
    return render_template("index.html")

# ================= PRODUCTS =================
@app.route("/products", methods=["GET", "POST"])
def products():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        try:
            price = float(request.form.get("price", 0))
            stock = int(request.form.get("stock", 0))
        except ValueError:
            flash("Invalid price or stock value!", "danger")
            return redirect(url_for("products"))
            
        if not name:
            flash("Product name is required!", "danger")
            return redirect(url_for("products"))
        if price <= 0:
            flash("Price must be greater than 0!", "danger")
            return redirect(url_for("products"))
        if stock < 0:
            flash("Stock cannot be negative!", "danger")
            return redirect(url_for("products"))
            
        db.products.insert_one({
            "name": name,
            "price": price,
            "stock": stock
        })
        flash(f"Product {name} added successfully!", "success")
        return redirect(url_for("products"))

    products = list(db.products.find())
    for p in products:
        p["_id"] = str(p["_id"])
    return render_template("products.html", products=products)

@app.route("/products/delete/<pid>", methods=["POST"])
def delete_product(pid):
    try:
        db.products.delete_one({"_id": ObjectId(pid)})
        flash("Product deleted successfully!", "success")
    except Exception as e:
        flash(f"Error deleting product: {str(e)}", "danger")
    return redirect(url_for("products"))

# ================= BILLING =================
@app.route("/billing", methods=["GET", "POST"])
def billing():
    products = list(db.products.find())
    for p in products:
        p["_id"] = str(p["_id"])

    if request.method == "POST":
        customer_name = request.form.get("CustomerName", "").strip()
        phone = request.form.get("Phone", "").strip()
        selected_ids = request.form.getlist("product")

        if not customer_name:
            flash("Customer name is required!", "danger")
            return redirect(url_for("billing"))

        items = []
        total = 0

        # Build items list
        for pid in selected_ids:
            try:
                qty = int(request.form.get(f"qty_{pid}", 0))
            except ValueError:
                flash("Invalid quantity value!", "danger")
                return redirect(url_for("billing"))
                
            if qty <= 0:
                continue

            product = db.products.find_one({"_id": ObjectId(pid)})
            if not product:
                flash(f"Product with id {pid} not found!", "danger")
                return redirect(url_for("billing"))

            # Check if enough stock is available
            if product["stock"] < qty:
                flash(f"Not enough stock for {product['name']}. Available: {product['stock']}, Requested: {qty}", "danger")
                return redirect(url_for("billing"))

            amount = product["price"] * qty
            items.append({
                "product_id": pid,
                "name": product["name"],
                "price": product["price"],
                "quantity": qty,
                "amount": amount
            })
            total += amount

        if not items:
            flash("No product selected or quantities are zero", "danger")
            return redirect(url_for("billing"))

        # Auto-create customer if not exists
        customer = db.customers.find_one({"name": customer_name})
        if not customer:
            db.customers.insert_one({
                "name": customer_name,
                "phone": phone
            })
            customer = db.customers.find_one({"name": customer_name})

        # Decrement stock
        for it in items:
            db.products.update_one(
                {"_id": ObjectId(it["product_id"])},
                {"$inc": {"stock": -it["quantity"]}}
            )

        bill = {
            "customer": {
                "name": customer["name"],
                "phone": customer.get("phone", "N/A")
            },
            "items": items,
            "total_amount": total,
            "created_at": datetime.now()
        }
        res = db.bills.insert_one(bill)
        flash(f"Bill generated successfully with ID: {str(res.inserted_id)}", "success")
        return redirect(url_for("bills"))

    return render_template("billing.html", products=products)

# ================= BILLS =================
@app.route("/bills")
def bills():
    docs = list(db.bills.find().sort("created_at", -1))
    for d in docs:
        d["_id"] = str(d["_id"])
        d["date_str"] = d.get("created_at").strftime("%Y-%m-%d %H:%M:%S") if d.get("created_at") else ""
    return render_template("bills.html", bills=docs)

@app.route("/bill/<bill_id>")
def bill_detail(bill_id):
    try:
        b = db.bills.find_one({"_id": ObjectId(bill_id)})
    except Exception:
        flash("Invalid bill ID", "danger")
        return redirect(url_for("bills"))

    if not b:
        flash("Bill not found", "warning")
        return redirect(url_for("bills"))

    b["_id"] = str(b["_id"])
    b["date_str"] = b["created_at"].strftime("%Y-%m-%d %H:%M:%S") if b.get("created_at") else ""
    return render_template("bill_detail.html", bill=b)

# ================= CUSTOMERS =================
@app.route("/customers")
def customers():
    docs = list(db.customers.find())
    for c in docs:
        c["_id"] = str(c["_id"])
    return render_template("customers.html", customers=docs)

if __name__ == "__main__":
    app.run(debug=True)
