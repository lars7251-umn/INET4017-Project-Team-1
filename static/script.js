function showMessage() {
    document.getElementById("msg").textContent =
    "JavaScript is working!";
    document.getElementById("showOrHide").onclick = hideMessage;
}
function hideMessage() {
    document.getElementById("msg").textContent = "";
    document.getElementById("showOrHide").onclick = showMessage;
}