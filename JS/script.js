gsap.registerPlugin(ScrollTrigger);

// Window Load event ensures everything (images, fonts) is ready
window.addEventListener('load', () => {
    const masterTl = gsap.timeline();

    // 1. LOADER PHASE
    masterTl.to(".loader-progress", {
        width: "100%",
        duration: 0.8,
        ease: "power2.inOut"
    })
    .to(".loader-content", {
        opacity: 0,
        y: -20,
        duration: 0.4
    })
    .to(".loader-bg-half.top", {
        yPercent: -100,
        duration: 0.8,
        ease: "expo.inOut"
    }, "-=0.2")
    .to(".loader-bg-half.bottom", {
        yPercent: 100,
        duration: 0.8,
        ease: "expo.inOut"
    }, "-=0.8")
    .set(".loader-wrapper", { display: "none" });

    // 2. HERO & NAV PHASE (Inhe ab sequence mein rakha hai bina hataye)
    masterTl.from(".logo-shield, .logo-text", {
        opacity: 0,
        x: -20,
        duration: 1,
        ease: "power3.out"
    }, "-=0.2")
    .from(".nav-item", {
        opacity: 0,
        y: -20,
        stagger: 0.1,
        duration: 0.8,
        ease: "power2.out"
    }, "-=0.8")
    .from(".hero-content-box > *", {
        opacity: 0,
        x: -50,
        stagger: 0.2,
        duration: 1,
        ease: "power3.out"
    }, "-=0.6")
    .from(".main-hero-img", {
        opacity: 0,
        scale: 0.9,
        duration: 1.2,
        ease: "power2.out"
    }, "-=1")
    .from(".achievement-card", {
        opacity: 0,
        y: 30,
        duration: 0.8,
        ease: "back.out(1.7)"
    }, "-=0.8")
    .add(() => {
        const enquiryModal = document.getElementById('enquiryModal');
        if(enquiryModal) {
            new bootstrap.Modal(enquiryModal).show();
        }
    }, "+=0.5");
});

// 3. SCROLL TRIGGERS (Independent Animations)

// Stats Section & Counters
gsap.from(".section-title, .stats-section .row.mb-5", {
    scrollTrigger: ".stats-section",
    opacity: 0,
    y: 30,
    duration: 1,
    ease: "power3.out"
});

gsap.from(".premium-divider .line", {
    scrollTrigger: ".stats-section",
    width: 0,
    opacity: 0,
    duration: 1.5,
    delay: 0.5,
    ease: "expo.out"
});

gsap.utils.toArray('.counter').forEach(function(el) {
    let target = { val: 0 };
    let endValue = parseFloat(el.getAttribute('data-target'));
    gsap.to(target, {
        val: endValue,
        duration: 2,
        scrollTrigger: { trigger: el, start: "top 85%" },
        onUpdate: function() {
            el.innerText = Math.ceil(target.val) + (endValue > 99 ? "+" : "");
        }
    });
});

// Sections Reveal Logic (Programs, Vision, Facilities, Events)
const sectionsToReveal = [
    { id: ".programs-section", items: ".program-item" },
    { id: ".chairman-section", items: ".vision-glass-card, .vision-text-box > *" },
    { id: ".facilities-section", items: ".facility-item" },
    { id: ".events-section", items: ".event-item" }
];

sectionsToReveal.forEach(sec => {
    gsap.from(sec.items, {
        scrollTrigger: { trigger: sec.id, start: "top 80%" },
        opacity: 0,
        y: 40,
        stagger: 0.15,
        duration: 1,
        ease: "power2.out"
    });
});

// Testimonial Horizontal Scroll
const track = document.querySelector(".testimonial-track");
if(track) {
    gsap.to(track, {
        x: () => -(track.scrollWidth - window.innerWidth / 1.5),
        ease: "none",
        scrollTrigger: {
            trigger: ".testimonial-horizontal-section",
            pin: true,
            scrub: 1,
            start: "top top",
            end: () => "+=" + track.scrollWidth,
            invalidateOnRefresh: true,
        }
    });

    gsap.to(".scrolling-watermark", {
        x: -400,
        ease: "none",
        scrollTrigger: {
            trigger: ".testimonial-horizontal-section",
            scrub: 2
        }
    });
}

// Footer Reveal
gsap.from(".footer-section .row", {
    scrollTrigger: { trigger: ".footer-section", start: "top 90%" },
    opacity: 0,
    y: 30,
    stagger: 0.2,
    duration: 1.2,
    ease: "power2.out"
});

// Handle Enquiry Form Submission
document.addEventListener('DOMContentLoaded', () => {
    const enquiryForm = document.getElementById('enquiryForm');
    if (enquiryForm) {
        enquiryForm.addEventListener('submit', (e) => {
            e.preventDefault(); // Prevent page reload
            
            // Hide enquiry modal
            const enquiryModalEl = document.getElementById('enquiryModal');
            const enquiryModalInstance = bootstrap.Modal.getInstance(enquiryModalEl);
            if (enquiryModalInstance) {
                enquiryModalInstance.hide();
            }
            
            // Show success modal
            const successModal = new bootstrap.Modal(document.getElementById('successModal'));
            successModal.show();
            
            // Reset form
            enquiryForm.reset();
        });
    }
});