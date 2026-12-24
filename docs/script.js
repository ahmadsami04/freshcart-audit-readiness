document.addEventListener("DOMContentLoaded", () => {
    const sections = document.querySelectorAll("main section[id]");
    const links = document.querySelectorAll(".sidebar nav a");

    function updateNavigation() {
        let current = "overview";

        sections.forEach(section => {
            if (section.getBoundingClientRect().top <= 150) {
                current = section.id;
            }
        });

        links.forEach(link => {
            const active =
                link.getAttribute("href") === `#${current}`;

            link.classList.toggle("active", active);

            if (active) {
                link.setAttribute("aria-current", "location");
            } else {
                link.removeAttribute("aria-current");
            }
        });
    }

    window.addEventListener("scroll", updateNavigation, {
        passive: true
    });

    window.addEventListener("resize", updateNavigation);

    updateNavigation();
});
