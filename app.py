from flask import Flask, render_template

app = Flask(__name__)

# --------------------------
# PRODUCTS
# --------------------------
PRODUCTS = [
    {"id": 1, "name": "baggy tee", "price": "£40", "image": "baggy_t.jpeg"},
    {"id": 2, "name": "baggy jeans", "price": "£80", "image": "baggy_jeans.jpeg"},
    {"id": 3, "name": "zip up hoodie", "price": "£90", "image": "zip_up.jpeg"},
    {"id": 4, "name": "bershka jacket", "price": "£120", "image": "bershka_jacket.jpeg"},
    {"id": 5, "name": "blue zip up", "price": "£95", "image": "blue_zip_up.jpeg"},
    {"id": 6, "name": "caps", "price": "£25", "image": "caps.jpeg"},
    {"id": 7, "name": "cornrows", "price": "£60", "image": "cornrows.jpeg"},
    {"id": 8, "name": "hats", "price": "£35", "image": "hats.jpeg"},
    {"id": 9, "name": "hats20", "price": "£30", "image": "hats20.jpeg"},
    {"id": 10, "name": "jacket", "price": "£110", "image": "jacket.jpeg"},
    {"id": 11, "name": "joggers", "price": "£65", "image": "joggers.jpeg"},
    {"id": 12, "name": "joyce", "price": "£55", "image": "joyce.jpeg"},
    {"id": 13, "name": "puffer", "price": "£130", "image": "puffer.jpeg"},
    {"id": 14, "name": "ski mask", "price": "£50", "image": "ski_mask.jpeg"},
    {"id": 15, "name": "street", "price": "£55", "image": "street.jpeg"},
    {"id": 16, "name": "thrift", "price": "£45", "image": "thrift.jpeg"},
]

# --------------------------
# ROUTES
# --------------------------
@app.route("/")
def index():
    return render_template("index.html", products=PRODUCTS)

@app.route("/shop")
def shop():
    return render_template("products.html", products=PRODUCTS)

@app.route("/specials")
def specials():
    return render_template("specials.html")

@app.route("/basket")
def basket():
    return render_template("basket.html")

if __name__ == "__main__":
    app.run(debug=True)
