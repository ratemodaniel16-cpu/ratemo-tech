// RATEMO TECH USER PORTAL

document.addEventListener("DOMContentLoaded", async () => {

    const { data, error } = await supabaseClient.auth.getUser();

    if (error || !data.user) {
        window.location.href = "../login.html";
        return;
    }

    const welcome = document.querySelector(".portal-container h1");

    const name = data.user.user_metadata.display_name || "User";

    welcome.textContent = `Welcome, ${name}!`;

    const dashboardButton = document.getElementById("dashboardButton");

    dashboardButton.addEventListener("click", () => {
        window.location.href = "../dashboard.html";
    });

});