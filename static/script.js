cart = []
wishlist = []
items = [
    { product: "iPhone 16", price: 999.99},
    { product: "Desktop Computer", price: 1499.99},
    { product: "Laptop", price: 1299.99},
    { product: "USB C Cable + Brick", price: 25.99},
    { product: "Wireless Mouse", price: 59.99},
    { product: "Wireless Keyboard", price: 109.99}
];

function showMessage() {
    document.getElementById("msg").textContent =
    "JavaScript is working!";
    document.getElementById("showOrHide").onclick = hideMessage;
}
function hideMessage() {
    document.getElementById("msg").textContent = "";
    document.getElementById("showOrHide").onclick = showMessage;
}
function addToCart(product, price) {
    cart.push ({product: product, price: price});
}
function removeFromCart(product) {
    cart = cart.filter(function(item) {
        return item.product !== product;
    });
}
function removeOneFromCart(product) {
    cart.forEach(function(item) {
        if (item.product === product) {
            let curIndex = cart.indexOf(item);
            cart.splice(curIndex, 1);
        }
    });
}
function addToWishlist(product, price) {
    wishlist.push ({product: product, price: price});
}
function removeFromWishlist(product) {
    wishlist = wishlist.filter(function(item) {
        return item.product !== product;
    });
}
function removeOneFromWishlist(product) {
    wishlist.forEach(function(item) {
        if (item.product === product) {
            let curIndex = wishlist.indexOf(item);
            wishlist.splice(curIndex, 1);
        }
    });
}
function showItemsCart() {
    let itemsDiv = document.getElementById("items");
    if (itemsDiv) {
        if (cart.length === 0) {
            let emptyCart = document.createElement("div");
            emptyCart.innerHTML = `No items currently in cart`;
            itemsDiv.appendChild(emptyCart);
        }
        cart.forEach(function(item) {
            let curItem = document.createElement("div");
            curItem.innerHTML = `${item.product} - $${item.price}
            <button onclick = "addToCart('${item.product}', ${item.price})">+</button>
            <button onclick = "removeOneFromCart('${item.product}')">-</button>
            <button onclick = "removeFromCart('${item.product}')">🗑️</button>`;
            itemsDiv.appendChild(curItem);
        });
    }
}
function showItemsWishlist() {
    let itemsDiv = document.getElementById("wishlist");
    if (itemsDiv) {
        if (wishlist.length === 0) {
            let emptyWishlist = document.createElement("div");
            emptyWishlist.innerHTML = `No items currently in wishlist`;
            itemsDiv.appendChild(emptyWishlist);

        }
        wishlist.forEach(function(item) {
            let curItem = document.createElement("div");
            curItem.innerHTML = `${item.product} - $${item.price}
            <button onclick = "addToWishlist('${item.product}', ${item.price})">+</button>
            <button onclick = "removeOneFromWishlist('${item.product}')">-</button>
            <button onclick = "removeFromWishlist('${item.product}')">🗑️</button>`;
            itemsDiv.appendChild(curItem);
        });
    }
}
function showItemsAvailable() {
    let itemsDiv = document.getElementById("itemsAvailable");
    if (itemsDiv) {
        items.forEach(function(item) {
            let curItem = document.createElement("div");
            curItem.innerHTML = `${item.product} - $${item.price}
            <button onclick = "addToWishlist('${item.product}', ${item.price})">+ Add to Wishlist</button>
            <button onclick = "addToCart('${item.product}', ${item.price})">+ Add to Cart</button>`;
            itemsDiv.appendChild(curItem);
        });
    }
}

//showItemsCart();
//showItemsAvailable();
//showItemsWishlist();