/* Haul Pass quiz engine — vanilla JS, zero dependencies.
   Loads a question set from data/<slug>.json, runs an interactive quiz with
   per-question explanations, shows a score, then reveals the email capture +
   book CTA. The email form posts to whatever the <form data-endpoint> points
   at (e.g. a Formspree/ConvertKit URL) — left as a placeholder for the owner. */

(function () {
  "use strict";

  var root = document.getElementById("quiz");
  if (!root) return;
  var slug = root.getAttribute("data-quiz");
  var LETTERS = ["A", "B", "C", "D", "E"];

  var state = { data: null, i: 0, score: 0, answered: false, results: [] };

  fetch("data/" + slug + ".json")
    .then(function (r) { if (!r.ok) throw new Error("load"); return r.json(); })
    .then(function (data) { state.data = data; renderQuestion(); })
    .catch(function () {
      root.innerHTML = '<div class="card"><p>Sorry — the quiz could not load. Please refresh the page.</p></div>';
    });

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }

  function renderQuestion() {
    var d = state.data, q = d.questions[state.i];
    state.answered = false;
    root.innerHTML = "";

    var card = el("div", "card");
    var pct = Math.round((state.i / d.questions.length) * 100);
    var bar = el("div", "progress", '<i style="width:' + pct + '%"></i>');
    card.appendChild(bar);
    card.appendChild(el("div", "q-topic", q.topic || ""));
    card.appendChild(el("div", "q-text", "Q" + (state.i + 1) + ". " + q.q));

    var ul = el("ul", "options");
    q.options.forEach(function (opt, idx) {
      var li = el("li", "opt");
      li.innerHTML = '<span class="letter">' + LETTERS[idx] + "</span><span>" + opt + "</span>";
      li.addEventListener("click", function () { choose(idx, li, ul, card, q); });
      ul.appendChild(li);
    });
    card.appendChild(ul);

    var foot = el("div", "quiz-foot");
    foot.appendChild(el("span", "muted", "Question " + (state.i + 1) + " of " + d.questions.length));
    var next = el("button", "btn btn-primary hidden", state.i === d.questions.length - 1 ? "See my score" : "Next question");
    next.id = "next";
    next.addEventListener("click", advance);
    foot.appendChild(next);
    card.appendChild(foot);

    root.appendChild(card);
    root.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function choose(idx, li, ul, card, q) {
    if (state.answered) return;
    state.answered = true;
    var correct = q.answer;
    var isRight = idx === correct;
    if (isRight) state.score++;
    state.results.push({ topic: q.topic, right: isRight });

    Array.prototype.forEach.call(ul.children, function (node, n) {
      node.classList.add("disabled");
      if (n === correct) node.classList.add("correct");
      if (n === idx && !isRight) node.classList.add("wrong");
    });

    var ex = el("div", "explain " + (isRight ? "ok" : "no"));
    ex.innerHTML = "<strong>" + (isRight ? "Correct." : "Not quite.") + "</strong> " + q.explain;
    ul.insertAdjacentElement("afterend", ex);

    document.getElementById("next").classList.remove("hidden");
  }

  function advance() {
    if (state.i < state.data.questions.length - 1) {
      state.i++;
      renderQuestion();
    } else {
      renderResult();
    }
  }

  function renderResult() {
    var d = state.data;
    var total = d.questions.length;
    var pct = Math.round((state.score / total) * 100);
    var passed = pct >= (d.passing || 80);

    // Weakest topics (for an honest "what to study next")
    var byTopic = {};
    state.results.forEach(function (r) {
      byTopic[r.topic] = byTopic[r.topic] || { right: 0, total: 0 };
      byTopic[r.topic].total++; if (r.right) byTopic[r.topic].right++;
    });
    var weak = Object.keys(byTopic).filter(function (t) {
      return byTopic[t].right < byTopic[t].total;
    });

    root.innerHTML = "";
    var card = el("div", "card");
    card.appendChild(el("div", "score-ring",
      '<div class="score-num ' + (passed ? "pass" : "fail") + '">' + pct + '%</div>' +
      '<div class="score-label">' + state.score + " of " + total + " correct &middot; " +
      (passed ? "that's a passing score" : "passing is " + (d.passing || 80) + "%") + "</div>"));

    var msg = passed
      ? "Solid. Keep your weak spots sharp and you'll walk in ready."
      : "Good start. The questions you missed are exactly where your study time should go.";
    card.appendChild(el("p", "center muted", msg));

    if (weak.length) {
      card.appendChild(el("h3", null, "Focus your study on:"));
      card.appendChild(el("p", "muted", weak.join(" &middot; ")));
    }

    var again = el("button", "btn btn-ghost", "Retake the quiz");
    again.addEventListener("click", function () { state.i = 0; state.score = 0; state.results = []; renderQuestion(); });
    card.appendChild(el("div", "center", "")).appendChild(again);

    root.appendChild(card);

    // Reveal capture + book CTA that live in the page (kept in HTML for SEO)
    ["capture", "book-cta-section"].forEach(function (id) {
      var node = document.getElementById(id);
      if (node) node.classList.remove("hidden");
    });
    var cap = document.getElementById("capture");
    if (cap) cap.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  // Honest email capture: real submit if an endpoint is set; otherwise a friendly fallback.
  document.addEventListener("submit", function (e) {
    var form = e.target.closest("form[data-endpoint]");
    if (!form) return;
    var endpoint = form.getAttribute("data-endpoint");
    if (!endpoint || endpoint.indexOf("PLACEHOLDER") !== -1) {
      e.preventDefault();
      form.innerHTML = '<p class="center"><strong>Thanks!</strong> ' +
        "(Connect this form to your email tool to start collecting addresses — see funnel/README.md.)</p>";
    }
    // else: let the form POST to the configured endpoint normally.
  });
})();
