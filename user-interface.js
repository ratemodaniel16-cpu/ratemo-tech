
// RATEMO TECH - USER PORTAL

document.addEventListener("DOMContentLoaded", async () => {

    const { data, error } = await supabaseClient.auth.getUser();

    // Check whether a user is logged in
    if (error || !data.user) {
        window.location.href = "../login.html";
        return;
    }

    // Display user's name
    const welcome = document.querySelector(".portal-container h1");

    const name = data.user.user_metadata.display_name || "User";

    welcome.textContent = `Welcome, ${name}!`;

});

// Open dashboard
function openDashboard() {
    window.location.href = "../dashboard.html";
}
