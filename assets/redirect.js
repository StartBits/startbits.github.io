// The top page only sends the visitor on: to the language they chose last time,
// otherwise to Japanese when the browser's first language is Japanese, otherwise to English.
(function () {
  var lang = null;
  try {
    lang = localStorage.getItem("lang");
  } catch (e) {
    // Storage can be blocked; fall back to the browser's language.
  }
  if (lang !== "en" && lang !== "ja") {
    var first = (navigator.languages && navigator.languages[0]) || navigator.language || "";
    lang = /^ja\b/i.test(first) ? "ja" : "en";
  }
  location.replace("/" + lang + "/" + location.hash);
})();
