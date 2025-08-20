// static/js/script.js
document.addEventListener("DOMContentLoaded", function(){
  const form = document.getElementById("testForm");
  if (!form) return;
  form.addEventListener("submit", function(e){
    // minimal client validation: ensure n>0
    const n = Number(form.n.value);
    const ap = Number(form.ap.value);
    if (!Number.isFinite(n) || n <= 0) {
      alert("Please enter a valid sample size (n > 0).");
      e.preventDefault();
    } else if (!(ap > 0 && ap < 0.5)) {
      alert("Enter alpha (α) between 0 and 0.5 (e.g., 0.05).");
      e.preventDefault();
    }
  });
});
