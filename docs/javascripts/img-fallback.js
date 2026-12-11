// If a product picture from another site fails to load, show a blank tile instead of a broken image.
document.addEventListener("error", function (e) {
  var t = e.target;
  if (t && t.tagName === "IMG" && t.closest(".bom-pic")) t.closest(".bom-pic").classList.add("no-img");
}, true);
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".bom-pic img").forEach(function (i) {
    if (i.complete && i.naturalWidth === 0 && i.getAttribute("loading") !== "lazy") i.closest(".bom-pic").classList.add("no-img");
  });
});
