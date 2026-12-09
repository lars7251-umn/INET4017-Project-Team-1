function editFormAction() {
    let wishlistOrCart = document.getElementById("cartOrWishlist");
    if (wishlistOrCart) {
        wishlistOrCart.addEventListener("change", function() {
            let curVal = wishlistOrCart.value;
            let formHeader = document.getElementById("formHeader");
            let form = document.getElementById("itemForm");
            let submitButton = document.getElementById("addToCart");
            if (curVal === "Cart") {
                formHeader.textContent = "Add Items To Your Cart";
                form.action = "/addToCart";
                submitButton.value = "Add Items To Cart";
            }
            else {
                formHeader.textContent = "Add Items To Your Wishlist";
                form.action = "/addToWishlist";
                submitButton.value = "Add Items To Wishlist";
            }
        });
    }
}
editFormAction();