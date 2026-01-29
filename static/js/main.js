// Mobile Navigation Toggle
document.addEventListener('DOMContentLoaded', function() {
    const navToggle = document.querySelector('.nav-toggle');
    const nav = document.querySelector('.nav');
    const hasSubmenu = document.querySelectorAll('.has-submenu');

    if (navToggle) {
        navToggle.addEventListener('click', function() {
            nav.classList.toggle('active');
        });
    }

    // Mobile submenu toggle
    hasSubmenu.forEach(function(item) {
        item.addEventListener('click', function(e) {
            if (window.innerWidth <= 768) {
                if (e.target.tagName === 'A' && e.target.nextElementSibling) {
                    e.preventDefault();
                    this.classList.toggle('active');
                }
            }
        });
    });

    // Close mobile nav when clicking outside
    document.addEventListener('click', function(e) {
        if (!e.target.closest('.header')) {
            nav.classList.remove('active');
        }
    });
});
