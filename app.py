from flask import Flask, render_template, request

app = Flask(__name__)
class Item:
    def __init__(self, product, number):
        self.product = product
        self.number = number

cart = []
wishlist = []
items = []

""" items.append(Item("iPhone 16", 999.99, 0))
items.append(Item("Desktop Computer", 1499.99, 0))
items.append(Item("Laptop", 1299.99, 0))
items.append(Item("USB C Cable + Brick", 25.99, 0))
items.append(Item("Wireless Mouse", 59.99, 0))
items.append(Item("Wireless Keyboard", 109.99, 0)) """

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/user/<name>")
def user(name):
    return render_template("index.html", username = name)

@app.route("/items")
def items():
    return render_template("items.html", product=items)

@app.route("/shoppingcart")
def shoppingcart():
    return render_template("shoppingcart.html")

@app.route("/wishlist")
def wishlist():
    return render_template("wishlist.html", wishlistItems=wishlist)

@app.route("/addToCart", methods=["POST"])
def addToCart():
    for key, value in request.form.items():
        if (value != "0"):
            newItem = Item(key, value)
            cart.append(newItem)

    return render_template("shoppingcart.html", cartItems=cart)



if __name__ == "__main__":
    app.run(debug=True)