// hide success flashes after few seconds (errors stay)
document.addEventListener("DOMContentLoaded", function () {
  var boxes = document.querySelectorAll(".flash");
  if (!boxes.length) return;

  setTimeout(function () {
    boxes.forEach(function (box) {
      if (box.classList.contains("error")) return;
      box.style.opacity = "0";
      setTimeout(function () {
        box.remove();
      }, 400);
    });
  }, 2500);
});
