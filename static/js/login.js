
document.getElementById("loginForm").addEventListener("submit", async function(event) {

    event.preventDefault();

    const loginData = {
        user_id: document.getElementById("user_id").value,
        password: document.getElementById("password").value,
        role: document.getElementById("role").value
    };

    try {
        const response = await fetch("/user/postlogin", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(loginData)
        });

        const data = await response.json();
        console.log("Full response:", data);
        console.log("Response keys:", Object.keys(data));

        if (!response.ok) {
            document.getElementById("loginMessage").textContent =
                data.detail || "Login failed";
            return;
        }

        sessionStorage.setItem("access_token", data.access_token);


        window.location.href = "/home";

    } catch (error) {
        document.getElementById("loginMessage").textContent =
            "Unable to connect to server";
    }
});
