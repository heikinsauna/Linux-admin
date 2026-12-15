const modal = document.getElementById("imageModal");
const modalImage = document.getElementById("modalImage");
const closeButton = document.getElementById("closeModal");

const imageButtons = document.querySelectorAll(".image-button");

let previousFocus = null;

// Open image
function openModal(image) {
    previousFocus = document.activeElement;

    modalImage.src = image.src;
    modalImage.alt = image.alt;

    modal.classList.add("active");
    modal.setAttribute("aria-hidden", "false");

    document.body.style.overflow = "hidden";

    closeButton.focus();
}

// Close image
function closeModal() {
    modal.classList.remove("active");
    modal.setAttribute("aria-hidden", "true");

    modalImage.removeAttribute("src");
    document.body.style.overflow = "";

    if (previousFocus) {
        previousFocus.focus();
    }
}

// Screenshot click
imageButtons.forEach(button => {
    button.addEventListener("click", () => {
        const image = button.querySelector("img");
        openModal(image);
    });
});

// Close button
closeButton.addEventListener("click", closeModal);

// Click outside image
modal.addEventListener("click", event => {
    if (event.target === modal) {
        closeModal();
    }
});

// Keyboard controls
document.addEventListener("keydown", event => {
    if (!modal.classList.contains("active")) {
        return;
    }

    if (event.key === "Escape") {
        closeModal();
    }

    if (event.key === "Tab") {
        event.preventDefault();
        closeButton.focus();
    }
});