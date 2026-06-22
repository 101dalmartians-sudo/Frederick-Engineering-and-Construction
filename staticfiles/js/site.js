document.addEventListener("DOMContentLoaded", function () {
    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("in-view");
                }
            });
        },
        { threshold: 0.15 }
    );

    document.querySelectorAll(".service-card, .project-card, .safety-card, .pill").forEach((el) => {
        observer.observe(el);
    });
});
