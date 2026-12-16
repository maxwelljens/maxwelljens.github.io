(function () {
  "use strict";

  var root = document.documentElement;
  var toggles = document.querySelectorAll("[data-theme-toggle]");

  function paint(dark) {
    root.classList.toggle("dark", dark);
    root.style.colorScheme = dark ? "dark" : "light";
    toggles.forEach(function (button) {
      button.setAttribute("aria-pressed", dark ? "true" : "false");
    });
  }

  function storedTheme() {
    try {
      return localStorage.getItem("theme");
    } catch (error) {
      return null;
    }
  }

  paint(root.classList.contains("dark"));

  toggles.forEach(function (button) {
    button.addEventListener("click", function () {
      var next = !root.classList.contains("dark");
      try {
        localStorage.setItem("theme", next ? "dark" : "light");
      } catch (error) {}
      paint(next);
    });
  });

  try {
    var media = window.matchMedia("(prefers-color-scheme: dark)");
    var onChange = function (event) {
      if (!storedTheme()) {
        paint(event.matches);
      }
    };
    if (media.addEventListener) {
      media.addEventListener("change", onChange);
    } else if (media.addListener) {
      media.addListener(onChange);
    }
  } catch (error) {}

  var copyLabel = document.body.dataset.copyLabel || "Copy code";
  var copiedLabel = document.body.dataset.copiedLabel || "Copied";

  function legacyCopy(text) {
    return new Promise(function (resolve, reject) {
      var area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      try {
        if (document.execCommand("copy")) {
          resolve();
        } else {
          reject(new Error("Copy command failed"));
        }
      } catch (error) {
        reject(error);
      } finally {
        area.remove();
      }
    });
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return new Promise(function (resolve, reject) {
        var settled = false;
        var finish = function (callback) {
          if (!settled) {
            settled = true;
            window.clearTimeout(timer);
            callback();
          }
        };
        var timer = window.setTimeout(function () {
          finish(function () {
            legacyCopy(text).then(resolve, reject);
          });
        }, 700);
        navigator.clipboard.writeText(text).then(
          function () {
            finish(resolve);
          },
          function () {
            finish(function () {
              legacyCopy(text).then(resolve, reject);
            });
          }
        );
      });
    }
    return legacyCopy(text);
  }

  function addCopyButtons() {
    document.querySelectorAll(".prose pre").forEach(function (pre) {
      var host = pre.closest(".highlight") || pre;
      if (host.querySelector(":scope > .code-copy")) {
        return;
      }
      var button = document.createElement("button");
      button.type = "button";
      button.className = "code-copy";
      button.textContent = copyLabel;
      button.setAttribute("aria-label", copyLabel);
      button.addEventListener("click", function () {
        var code = pre.querySelector("code");
        var text = code ? code.textContent : pre.textContent;
        copyText(text)
          .then(function () {
            button.textContent = copiedLabel;
            button.classList.add("is-copied");
            window.setTimeout(function () {
              button.textContent = copyLabel;
              button.classList.remove("is-copied");
            }, 1800);
          })
          .catch(function () {});
      });
      host.appendChild(button);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", addCopyButtons);
  } else {
    addCopyButtons();
  }
})();
