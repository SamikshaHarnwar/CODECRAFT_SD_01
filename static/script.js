function convertTemp() {
    const temp = document.getElementById("temperature").value;
    const unit = document.getElementById("unit").value;

    fetch("/convert", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            temperature: temp,
            unit: unit
        })
    })
    .then(response => response.json())
    .then(data => {
        let output = "";
        for (let key in data) {
            output += `${key}: ${data[key]}<br>`;
        }
        document.getElementById("result").innerHTML = output;
    });
}
