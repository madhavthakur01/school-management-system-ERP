// Ensure DOM is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    
    // Sidebar Toggle Logic for Mobile/Tablet
    const sidebarToggleTop = document.getElementById('sidebarToggleTop');
    if (sidebarToggleTop) {
        sidebarToggleTop.addEventListener('click', function(e) {
            e.preventDefault();
            document.body.classList.toggle('sidebar-toggled');
        });
    }

    // Prevent # links from jumping to top page
    const hashLinks = document.querySelectorAll('a[href="#"]');
    hashLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if(!this.hasAttribute('data-bs-toggle')) {
                // Let bootstrap handle toggle, but prevent scroll jump
                e.preventDefault();
            }
        });
    });

    // Make sidebar links dynamically active based on current URL
    const currentUrl = window.location.pathname.split('/').pop() || 'admin-dashboard.html';
    const sidebarLinks = document.querySelectorAll('#sidebar .nav-link, #sidebar .collapse-item');
    
    // Clear any hardcoded active classes first
    document.querySelectorAll('#sidebar .nav-item.active').forEach(el => el.classList.remove('active'));

    sidebarLinks.forEach(link => {
        const linkUrl = link.getAttribute('href');
        // Check if the link matches the current URL exactly (ignore # placeholders)
        if (linkUrl && linkUrl !== '#' && currentUrl === linkUrl) {
            
            if(link.classList.contains('collapse-item')) {
                // Submenu active state mapping
                link.classList.add('fw-bold');
                link.style.color = "var(--admin-gold)";
                link.style.background = "rgba(255, 255, 255, 0.05)";
                
                // Open the parent collapse
                const parentCollapse = link.closest('.collapse');
                if (parentCollapse) {
                    parentCollapse.classList.add('show');
                    const parentNav = parentCollapse.previousElementSibling;
                    if(parentNav && parentNav.classList.contains('nav-link')) {
                        parentNav.classList.remove('collapsed');
                        parentNav.setAttribute('aria-expanded', 'true');
                        parentNav.parentElement.classList.add('active'); 
                    }
                }
            } else {
                // Top level active state
                link.parentElement.classList.add('active');
            }
        }
    });

    // GSAP Entrance Animations
    if (typeof gsap !== 'undefined') {
        
        // Staggered reveal for Summary Cards
        gsap.from(".admin-card", {
            opacity: 0,
            y: 30,
            stagger: 0.1,
            duration: 0.8,
            ease: "power2.out",
            delay: 0.1
        });

        // Additional elements reveal
        gsap.from(".card-header-premium, .table-responsive, .timeline, .list-group", {
            opacity: 0,
            y: 20,
            duration: 0.8,
            ease: "power2.out",
            delay: 0.5
        });
    }

});
