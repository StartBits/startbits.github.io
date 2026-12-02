// Remember the language the visitor picks with the JA / EN switch,
// so the top page sends them there next time instead of following the browser.
document.addEventListener("click", function (event) {
  var link = event.target.closest && event.target.closest("a[data-lang]");
  if (!link) return;
  try {
    localStorage.setItem("lang", link.getAttribute("data-lang"));
  } catch (e) {
    // Storage can be blocked; the link still works, it just isn't remembered.
  }
});
