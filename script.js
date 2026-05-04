async function predict() {

    let data = {
        transaction_id: 0,
        amount: parseFloat(document.getElementById("amount").value),
        transaction_hour: parseInt(document.getElementById("hour").value),
        merchant_category: 0,
        foreign_transaction: 0,
        location_mismatch: 0,
        device_trust_score: parseFloat(document.getElementById("device").value),
        velocity_last_24h: parseFloat(document.getElementById("velocity").value),
        cardholder_age: parseInt(document.getElementById("age").value)
    };

    let response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
    });

    let result = await response.json();

    let box = document.getElementById("result");

    box.innerHTML = `<b>Probability:</b> ${result.probability.toFixed(3)} <br> ${result.result}`;

    // Remove old classes
    box.classList.remove("fraud", "legit");

    // Apply color
    if (result.probability > 0.7) {
        box.classList.add("fraud");
    } else {
        box.classList.add("legit");
    }
}

// Toggle theme
document.getElementById("themeToggle").addEventListener("change", function() {
    document.body.classList.toggle("light-mode");
});