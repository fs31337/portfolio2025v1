gsap.registerPlugin(ScrollTrigger);

/** Horizontal projects */
const projectsTrack = document.querySelector(".projects");
const projectCards = gsap.utils.toArray(".project");
const progressFill = document.querySelector("#projects-progress-fill");
const progressCurrent = document.querySelector("#project-current");
const progressDots = gsap.utils.toArray(".projects-progress__dots button");

function getScrollAmount() {
  return -(projectsTrack.scrollWidth - window.innerWidth);
}

function updateProjectProgress(progress) {
  const activeIndex = Math.min(
    projectCards.length - 1,
    Math.round(progress * (projectCards.length - 1))
  );

  progressFill.style.transform = `scaleX(${progress})`;
  progressCurrent.textContent = String(activeIndex + 1).padStart(2, "0");

  progressDots.forEach((dot, index) => {
    dot.classList.toggle("is-active", index === activeIndex);
    dot.setAttribute("aria-current", index === activeIndex ? "true" : "false");
  });
}

const projectsTween = gsap.to(projectsTrack, {
  x: getScrollAmount,
  duration: 3,
  ease: "none",
});

const projectsTrigger = ScrollTrigger.create({
  trigger: ".projectsWrapper",
  start: "top top",
  end: () => `+=${getScrollAmount() * -1}`,
  pin: true,
  animation: projectsTween,
  scrub: 1,
  invalidateOnRefresh: true,
  onUpdate: (self) => updateProjectProgress(self.progress),
});

progressDots.forEach((dot, index) => {
  dot.addEventListener("click", () => {
    const progress = index / (projectCards.length - 1);
    const targetScroll =
      projectsTrigger.start +
      (projectsTrigger.end - projectsTrigger.start) * progress;

    window.scrollTo({
      top: targetScroll,
      behavior: reduceMotion ? "auto" : "smooth",
    });
  });
});

updateProjectProgress(0);
window.addEventListener("load", () => ScrollTrigger.refresh());

/** Seamless contact marquees */
const reduceMotion = window.matchMedia(
  "(prefers-reduced-motion: reduce)"
).matches;
let marqueeAnimations = [];
let marqueeResizeTimer;

function setupContactMarquees() {
  marqueeAnimations.forEach((animation) => animation.kill());
  marqueeAnimations = [];

  if (reduceMotion) return;

  document.querySelectorAll(".marquee-wrapper").forEach((wrapper) => {
    const track = wrapper.querySelector(".marquee-track");
    const firstGroup = wrapper.querySelector(".marquee-group");
    const distance = firstGroup.getBoundingClientRect().width;
    const movesRight = wrapper.classList.contains("marquee-wrapper--bottom");
    const duration = distance / 90;

    const animation = gsap.fromTo(
      track,
      { x: movesRight ? -distance : 0 },
      {
        x: movesRight ? 0 : -distance,
        duration,
        ease: "none",
        repeat: -1,
        force3D: true,
      }
    );

    marqueeAnimations.push(animation);
  });
}

(document.fonts?.ready || Promise.resolve()).then(setupContactMarquees);
window.addEventListener("resize", () => {
  window.clearTimeout(marqueeResizeTimer);
  marqueeResizeTimer = window.setTimeout(setupContactMarquees, 150);
});
/** Home reveal */
ScrollTrigger.create({
  trigger: "#home",
  pin: "#about",
  start: "top top",
  end: "bottom top",
  scrub: true,
  pinSpacing: false,
});
