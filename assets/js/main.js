// =========================================================================
//  Global Transitions — Site Interactions
//  Hamburger Menu + Scroll Fade-In Animations
// =========================================================================

document.addEventListener('DOMContentLoaded', () => {

    // ---- Hamburger Menu ----
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');

    if (hamburger && navLinks) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            navLinks.classList.toggle('open');
        });

        // Close menu when a link is clicked
        navLinks.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                hamburger.classList.remove('active');
                navLinks.classList.remove('open');
            });
        });
    }

    // ---- Scroll Fade-In ----
    const faders = document.querySelectorAll('.fade-in');

    if (faders.length > 0 && 'IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.15 });

        faders.forEach(el => observer.observe(el));
    } else {
        // Fallback: just show everything
        faders.forEach(el => el.classList.add('visible'));
    }
});
