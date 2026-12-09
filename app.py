from flask import Flask, render_template, request

app = Flask(__name__)
class Item:
    def __init__(self, product, price, number):
        self.product = product
        self.price = price
        self.number = number

cartItems = []
wishlistItems = []
itemsList = []

def isListActive(list):
    for item in list:
        if item.number > 0:
            return True
    return False

itemsList.append(Item("iPhone 16", 999.99, 0))
itemsList.append(Item("Desktop Computer", 1499.99, 0))
itemsList.append(Item("Laptop", 1299.99, 0))
itemsList.append(Item("USB C Cable + Brick", 25.99, 0))
itemsList.append(Item("Wireless Mouse", 59.99, 0))
itemsList.append(Item("Wireless Keyboard", 109.99, 0))

cartItems.append(Item("iPhone 16", 999.99, 0))
cartItems.append(Item("Desktop Computer", 1499.99, 0))
cartItems.append(Item("Laptop", 1299.99, 0))
cartItems.append(Item("USB C Cable + Brick", 25.99, 0))
cartItems.append(Item("Wireless Mouse", 59.99, 0))
cartItems.append(Item("Wireless Keyboard", 109.99, 0))

wishlistItems.append(Item("iPhone 16", 999.99, 0))
wishlistItems.append(Item("Desktop Computer", 1499.99, 0))
wishlistItems.append(Item("Laptop", 1299.99, 0))
wishlistItems.append(Item("USB C Cable + Brick", 25.99, 0))
wishlistItems.append(Item("Wireless Mouse", 59.99, 0))
wishlistItems.append(Item("Wireless Keyboard", 109.99, 0))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/items")
def items():
    return render_template("items.html", product=itemsList)

@app.route("/shoppingcart")
def shoppingcart():
    return render_template("shoppingcart.html", cartItems=cartItems, active = isListActive(cartItems))

@app.route("/wishlist")
def wishlist():
    return render_template("wishlist.html", wishlistItems=wishlistItems, active = isListActive(wishlistItems))

@app.route("/addToCart", methods=["POST"])
def addToCart():
    for key, value in request.form.items():
        if (value != "0"):
            for item in cartItems:
                if item.product == key:
                    item.number += int(value)

    return render_template("shoppingcart.html", cartItems=cartItems, active = isListActive(cartItems))

@app.route("/addToWishlist", methods=["POST"])
def addToWishlist():
    for key, value in request.form.items():
        if (value != "0"):
            for item in wishlistItems:
                if item.product == key:
                    item.number += int(value)
    return render_template("wishlist.html", wishlistItems=wishlistItems, active = isListActive(wishlistItems))

@app.route("/addQuantity/<product>/<list>", methods=["POST"])
def addQuantity(product, list):
    if list == "cartItems":
        for item in cartItems:
            if item.product == product:
                item.number += 1
        return render_template("shoppingcart.html", cartItems = cartItems, active = isListActive(cartItems))
    else:
        for item in wishlistItems:
            if item.product == product:
                item.number += 1
        return render_template("wishlist.html", wishlistItems = wishlistItems, active = isListActive(wishlistItems))

@app.route("/removeQuantity/<product>/<list>", methods=["POST"])
def removeQuantity(product, list):
    if list == "cartItems":
        for item in cartItems:
            if item.product == product:
                if item.number > 0:
                    item.number -= 1
        return render_template("shoppingcart.html", cartItems = cartItems, active = isListActive(cartItems))
    else:
        for item in wishlistItems:
            if item.product == product:
                if item.number > 0:
                    item.number -= 1
        return render_template("wishlist.html", wishlistItems = wishlistItems, active = isListActive(wishlistItems))

@app.route("/removeAll/<product>/<list>", methods=["POST"])
def removeAll(product, list):
    if list == "cartItems":
        for item in cartItems:
            if item.product == product:
                item.number = 0
        return render_template("shoppingcart.html", cartItems = cartItems, active = isListActive(cartItems))
    else:
        for item in wishlistItems:
            if item.product == product:
                item.number = 0
        return render_template("wishlist.html", wishlistItems = wishlistItems, active = isListActive(wishlistItems))





if __name__ == "__main__":
    app.run(debug=True)