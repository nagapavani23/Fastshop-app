const API_URL = "http://localhost:8000/items";

async function fetchItems() {
    const res = await fetch(API_URL);
    const items = await res.json();
    const ul = document.getElementById("items-list");
    ul.innerHTML = "";
    items.forEach(item => {
        const li = document.createElement("li");
        li.textContent = `${item.id}: ${item.name}`;
        ul.appendChild(li);
    });
}

async function addItem() {
    const nameInput = document.getElementById("item-name");
    const name = nameInput.value.trim();
    if (!name) return alert("Enter item name");

    await fetch(API_URL, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name})
    });
    nameInput.value = "";
    fetchItems();
}

window.onload = fetchItems;

