(function () {
  "use strict";

  var container = document.querySelector("[data-search]");
  if (!container) {
    return;
  }

  var form = container.querySelector("[data-search-form]");
  var input = container.querySelector("#search-input");
  var status = container.querySelector("[data-search-status]");
  var results = container.querySelector("[data-search-results]");
  var meta = container.querySelector("[data-search-meta]");
  var indexURL = container.dataset.index;
  var labels = {
    loading: meta.dataset.loading,
    error: meta.dataset.error,
    empty: meta.dataset.empty,
    one: meta.dataset.resultOne,
    many: meta.dataset.resultMany
  };
  var documents = null;
  var loadError = false;
  var timer = null;

  function normalize(value) {
    return String(value || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/ł/g, "l")
      .replace(/\s+/g, " ")
      .trim();
  }

  function tokenize(value) {
    return normalize(value)
      .split(" ")
      .filter(function (token) {
        return token.length > 0;
      });
  }

  function count(haystack, needle) {
    if (!needle) {
      return 0;
    }
    var total = 0;
    var position = 0;
    while ((position = haystack.indexOf(needle, position)) !== -1) {
      total += 1;
      position += needle.length;
    }
    return total;
  }

  function prepare(items) {
    return items.map(function (item) {
      var tags = Array.isArray(item.tags) ? item.tags.join(" ") : "";
      return {
        raw: item,
        title: normalize(item.title),
        description: normalize(item.description),
        tags: normalize(tags),
        content: normalize(item.content),
        all: normalize([item.title, item.description, tags, item.content].join(" "))
      };
    });
  }

  function score(document, query, tokens) {
    if (!tokens.every(function (token) { return document.all.indexOf(token) !== -1; })) {
      return 0;
    }
    var total = 1;
    if (document.title.indexOf(query) !== -1) {
      total += 40;
    }
    tokens.forEach(function (token) {
      if (document.title.indexOf(token) === 0) {
        total += 16;
      } else if (document.title.indexOf(token) !== -1) {
        total += 10;
      }
      if (document.description.indexOf(token) !== -1) {
        total += 4;
      }
      if (document.tags.indexOf(token) !== -1) {
        total += 5;
      }
      total += Math.min(count(document.content, token), 5);
    });
    return total;
  }

  function excerpt(document, tokens) {
    var source = document.raw.description || document.raw.summary || document.raw.content || "";
    source = source.replace(/\s+/g, " ").trim();
    var plain = normalize(source);
    var first = -1;
    tokens.forEach(function (token) {
      var position = plain.indexOf(token);
      if (position !== -1 && (first === -1 || position < first)) {
        first = position;
      }
    });
    if (first === -1) {
      if (source.length <= 180) {
        return source;
      }
      var cut = source.lastIndexOf(" ", 180);
      return source.slice(0, cut > 0 ? cut : 180).trim() + "…";
    }
    var start = Math.max(0, first - 60);
    var end = Math.min(source.length, first + 120);
    if (start > 0) {
      var firstSpace = source.indexOf(" ", start);
      if (firstSpace !== -1 && firstSpace < first) {
        start = firstSpace + 1;
      }
    }
    if (end < source.length) {
      var lastSpace = source.lastIndexOf(" ", end);
      if (lastSpace > first) {
        end = lastSpace;
      }
    }
    return (start > 0 ? "… " : "") + source.slice(start, end).trim() + (end < source.length ? " …" : "");
  }

  function clearResults() {
    results.replaceChildren();
    status.textContent = "";
  }

  function render() {
    var query = normalize(input.value);
    if (!query) {
      clearResults();
      return;
    }
    if (loadError) {
      status.textContent = labels.error;
      return;
    }
    if (!documents) {
      status.textContent = labels.loading;
      return;
    }

    var tokens = tokenize(input.value);
    var matches = documents
      .map(function (document) {
        return { document: document, score: score(document, query, tokens) };
      })
      .filter(function (entry) {
        return entry.score > 0;
      })
      .sort(function (a, b) {
        if (b.score !== a.score) {
          return b.score - a.score;
        }
        return String(b.document.raw.date).localeCompare(String(a.document.raw.date));
      })
      .slice(0, 20);

    results.replaceChildren();
    if (matches.length === 0) {
      status.textContent = labels.empty + " „" + input.value.trim() + "”";
      return;
    }

    status.textContent = matches.length + " " + (matches.length === 1 ? labels.one : labels.many);
    var fragment = document.createDocumentFragment();

    matches.forEach(function (entry) {
      var doc = entry.document;
      var item = doc.raw;
      var listItem = document.createElement("li");
      listItem.className = "search-result";

      var metaLine = document.createElement("p");
      metaLine.className = "search-result-meta";
      var dateParts = String(item.date || "").split("-");
      metaLine.textContent = dateParts.length === 3 ? dateParts.join(".") : String(item.date || "");
      if (item.readingTime) {
        metaLine.textContent += " / " + item.readingTime + " min";
      }

      var heading = document.createElement("h3");
      heading.className = "search-result-title";
      var link = document.createElement("a");
      link.href = item.permalink;
      link.textContent = item.title;
      heading.appendChild(link);

      var description = document.createElement("p");
      description.className = "search-result-desc";
      description.textContent = excerpt(doc, tokens);

      listItem.append(metaLine, heading, description);

      if (Array.isArray(item.tags) && item.tags.length > 0) {
        var tagsLine = document.createElement("p");
        tagsLine.className = "search-result-tags";
        tagsLine.textContent = item.tags.map(function (tag) { return "#" + tag; }).join("  ");
        listItem.appendChild(tagsLine);
      }

      fragment.appendChild(listItem);
    });

    results.appendChild(fragment);
  }

  function syncURL() {
    if (!window.history || !window.history.replaceState) {
      return;
    }
    var url = new URL(window.location.href);
    var value = input.value.trim();
    if (value) {
      url.searchParams.set("q", value);
    } else {
      url.searchParams.delete("q");
    }
    window.history.replaceState(null, "", url.toString());
  }

  function scheduleRender() {
    window.clearTimeout(timer);
    timer = window.setTimeout(render, 100);
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    syncURL();
    render();
  });

  input.addEventListener("input", scheduleRender);

  var initial = new URLSearchParams(window.location.search).get("q");
  if (initial) {
    input.value = initial;
    render();
  }

  status.textContent = labels.loading;
  fetch(indexURL)
    .then(function (response) {
      if (!response.ok) {
        throw new Error("Search index request failed");
      }
      return response.json();
    })
    .then(function (items) {
      documents = prepare(Array.isArray(items) ? items : []);
      loadError = false;
      if (input.value.trim()) {
        render();
      } else {
        status.textContent = "";
      }
    })
    .catch(function () {
      loadError = true;
      status.textContent = labels.error;
    });
})();
