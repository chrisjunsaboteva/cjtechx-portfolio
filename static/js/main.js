
document.addEventListener("DOMContentLoaded", function () {
    const html = document.documentElement;
    const themeToggle = document.getElementById("themeToggle");
    const backToTop = document.getElementById("backToTop");

    // Load the saved theme.
    const savedTheme = localStorage.getItem("cjtechx-theme") || "light";

    html.setAttribute("data-bs-theme", savedTheme);

    function updateThemeIcon() {
        if (!themeToggle) return;

        const icon = themeToggle.querySelector("i");

        if (!icon) return;

        if (html.getAttribute("data-bs-theme") === "dark") {
            icon.className = "fas fa-sun";
        } else {
            icon.className = "fas fa-moon";
        }
    }

    updateThemeIcon();

    // Toggle light and dark themes.
    if (themeToggle) {
        themeToggle.addEventListener("click", function () {
            const currentTheme = html.getAttribute("data-bs-theme");
            const newTheme = currentTheme === "dark" ? "light" : "dark";

            html.setAttribute("data-bs-theme", newTheme);
            localStorage.setItem("cjtechx-theme", newTheme);

            updateThemeIcon();
        });
    }

    // Show back-to-top button when scrolling.
    window.addEventListener("scroll", function () {
        if (!backToTop) return;

        if (window.scrollY > 300) {
            backToTop.classList.add("show");
        } else {
            backToTop.classList.remove("show");
        }
    });

    // Scroll back to the top.
    if (backToTop) {
        backToTop.addEventListener("click", function () {
            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });
        });
    }
});
