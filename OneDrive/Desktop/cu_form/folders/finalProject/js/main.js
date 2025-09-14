// Simple interactivity for your site

// Example: Contact form submission
const contactForm = document.getElementById("contactForm");

if (contactForm) {
  contactForm.addEventListener("submit", function (e) {
    e.preventDefault();
    alert("Thank you! Your message has been sent.");
    contactForm.reset();
  });
}

// Example: Highlight active nav link
const navLinks = document.querySelectorAll("nav a");

navLinks.forEach(link => {
  if (link.href === window.location.href) {
    link.style.textDecoration = "underline";
  }
});
