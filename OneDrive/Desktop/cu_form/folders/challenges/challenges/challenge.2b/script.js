const button = document.getElementById("next");
const container = document.getElementById("body");

button.addEventListener("mouseover", e => {
    container.style.backgroundColor = "red";
});
button.addEventListener("mouseout", e => {
    container.style.backgroundColor = "white";
});
console.log("challenge 2b done by blue_hawaii");