import { fetchAndApplyData } from "./utils.js";
const json = "../output/monsters.json"; // take all monsters even if some don't have images
// const json = "../output/monsters_with_imgs.json"; // to ensure all monsters have images

// fetchAndApplyData(json, 3);

//////////////////////////////////////////////////////////////////////////////
// json/list switch

const elementA = document.getElementById(
  "monster-list__container"
) as HTMLElement;
const elementB = document.getElementById("json__container") as HTMLElement;
const toggleButton = document.getElementById(
  "toggle-button"
) as HTMLButtonElement;

let showA = true;

toggleButton.addEventListener("click", () => {
  if (showA) {
    elementA.style.display = "none";
    elementB.style.display = "block";
  } else {
    elementA.style.display = "block";
    elementB.style.display = "none";
  }
  showA = !showA;
});

//////////////////////////////////////////////////////////////////////////////
// Back to top button

//Get the button
let mybutton = document.getElementById("btn-back-to-top");

// When the user scrolls down 20px from the top of the document, show the button
window.onscroll = function () {
  scrollFunction();
};

window.addEventListener("scroll", scrollFunction);
var dist_threshold = 400;

function scrollFunction() {
  var position = document.documentElement.scrollTop;
  mybutton.style.transition =
    "visibility 0.5s, opacity 0.5s, transform 0.2s, background-color 0.2s";
  if (document.body.scrollTop > dist_threshold || position > dist_threshold) {
    // mybutton.style.display = "block";
    mybutton.style.opacity = "1";
    mybutton.style.visibility = "visible";
  } else {
    // mybutton.style.opacity = position / dist_threshold;
    mybutton.style.opacity = "0";
    mybutton.style.visibility = "hidden";
    // mybutton.style.display = "none";
  }
}
// When the user clicks on the button, scroll to the top of the document
mybutton.addEventListener("click", backToTop);

function backToTop() {
  document.body.scrollTop = 0;
  document.documentElement.scrollTop = 0;
}

//////////////////////////////////////////////////////////////////////////////
// Randomomizer form handling

const form = document.getElementById("randomizerForm");

form.addEventListener("submit", function (event) {
  event.preventDefault(); // prevent page reload
  const value = (document.getElementById("monster_count") as HTMLInputElement)
    .value;
  document.querySelectorAll<HTMLElement>(".expanded-header").forEach(element => {
    element.classList.remove("expanded-header")
  });

  // console.log("Submitted number:", Number(value));
  fetchAndApplyData(json, Number(value));
});
