const RASPI_API = "http://192.168.1.172:5000/data";

function update() {
    fetch(RASPI_API)
        .then(res => res.json())
        .then(data => {
            document.getElementById("volt").innerText = data.voltage.toFixed(3);
            document.getElementById("bpm").innerText = data.bpm ? data.bpm.toFixed(1) : "---";
            document.getElementById("status").innerText = "Connected";

            // kirim ke DB di laptop
            fetch("/store", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify(data)
            });
        })
        .catch(err => {
            document.getElementById("status").innerText = "Disconnected...";
        });
}

setInterval(update, 300);
