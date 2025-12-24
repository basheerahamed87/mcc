const API = "http://127.0.0.1:8000";


if (document.getElementById("loginForm")) {
    document.getElementById("loginForm").addEventListener("submit", async (e) => {
        e.preventDefault();

        let res = await fetch(`${API}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                email: email.value,
                password: password.value
            })
        });

        let data = await res.json();

        if (data.token) {
            localStorage.setItem("token", data.token);
            window.location.href = "dashboard.html";
        } else {
            alert("Login failed");
        }
    });
}


if (document.getElementById("productionForm")) {
    productionForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        let res = await fetch(`${API}/production/batch`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + localStorage.getItem("token")
            },
            body: JSON.stringify({
                batch_no: batch_no.value,
                parameters: parameters.value
            })
        });

        alert("Batch Saved!");
    });
}


if (document.getElementById("qualityForm")) {
    qualityForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        let res = await fetch(`${API}/ml/predict-quality`, {
            method: "POST",
            headers: {"Content-Type":"application/json"},
            body: qualityInput.value
        });

        let data = await res.json();
        resultBox.innerHTML = "<pre>" + JSON.stringify(data, null, 2) + "</pre>";
    });
}


async function sendMessage() {
    const msg = userMessage.value;

    let res = await fetch(`${API}/ai/chat`, {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body: JSON.stringify({ message: msg })
    });

    let data = await res.json();

    chatBox.innerHTML += `<p><b>You:</b> ${msg}</p>`;
    chatBox.innerHTML += `<p><b>AI:</b> ${data.reply}</p>`;
    userMessage.value = "";
}
