// Simple typewriter effect for the avatar speech

const messages = [
  "Hej! I am Dania – a data engineer who enjoys turning finance into code.",
  "For Kivra I designed a small prototype called KivraFinX that automates revenue events into finance ready tables.",
  "My goal is to help you build an automation first finance function that is transparent, auditable, and fast."
];

let currentMessage = 0;
let currentIndex = 0;
let isDeleting = false;
const speed = 40;
const pauseBetween = 1800;

function typeLoop() {
  const el = document.getElementById("avatar-text");
  if (!el) return;

  const full = messages[currentMessage];

  if (!isDeleting) {
    currentIndex++;
    el.textContent = full.slice(0, currentIndex);
    if (currentIndex === full.length) {
      isDeleting = true;
      setTimeout(typeLoop, pauseBetween);
      return;
    }
  } else {
    currentIndex--;
    el.textContent = full.slice(0, currentIndex);
    if (currentIndex === 0) {
      isDeleting = false;
      currentMessage = (currentMessage + 1) % messages.length;
    }
  }
  setTimeout(typeLoop, isDeleting ? speed / 1.4 : speed);
}

document.addEventListener("DOMContentLoaded", () => {
  typeLoop();
});
