/* Notebook drill: one cell per function. Run a cell to call the function with fixed inputs and
   see what it returned, and whether that is correct. Cells are saved together as one file with
   a "# %% name" line before each cell. */
(function () {
  "use strict";
  var D = window.DRILL;
  var G = window.Grind;
  var $ = function (id) { return document.getElementById(id); };

  var statusEl = $("kernel-status"), stopBtn = $("stop"), runAllBtn = $("run-all"), saveState = $("save-state");
  var kernel = new G.Kernel(function (status, detail) {
    statusEl.dataset.status = status;
    statusEl.textContent = G.statusText(status, detail);
    stopBtn.hidden = status !== "busy";
  });

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  // ---------- cells ----------
  var cells = D.cells.map(function (c, i) {
    var root = $("cell-" + c.name);
    var cell = {
      name: c.name, starter: c.starter.replace(/\s+$/, ""), checks: c.checks, root: root, index: i,
      verdict: root.querySelector(".drill-verdict"),
      list: root.querySelector(".check-list"),
      output: new G.Output(root.querySelector(".output")),
      answer: root.querySelector(".drill-answer"),
      correct: false,
    };
    cell.editor = new G.Editor(root.querySelector("textarea"), {
      lineNumbers: false,
      onRun: function () { run(cell); },
      onRunAdvance: function () { run(cell); focusCell(i + 1); },
    });
    cell.editor.onChange(function () {
      if (cell.root.dataset.state !== "new") setState(cell, "edited");
      saveState.textContent = "Editing…";
      saveSoon();
    });
    root.querySelector(".run-cell").addEventListener("click", function () { run(cell); });
    root.querySelector(".show-answer").addEventListener("click", function () { showAnswer(cell); });
    root.querySelector(".use-answer").addEventListener("click", function () {
      cell.editor.setValue(cell.answer.querySelector("code").textContent);
      run(cell);
    });
    var resetBtn = root.querySelector(".reset-cell");
    resetBtn.addEventListener("click", function () {
      if (cell.editor.getValue() === cell.starter) return;
      if (!resetBtn.dataset.armed) {
        resetBtn.dataset.armed = "1";
        resetBtn.textContent = "Click again to erase";
        setTimeout(function () { delete resetBtn.dataset.armed; resetBtn.textContent = "Reset"; }, 4000);
        return;
      }
      delete resetBtn.dataset.armed;
      resetBtn.textContent = "Reset";
      cell.editor.setValue(cell.starter);
      clearResult(cell);
      setState(cell, "new");
    });
    return cell;
  });

  function focusCell(i) {
    var next = cells[i];
    if (!next) return;
    next.root.scrollIntoView({ behavior: "smooth", block: "center" });
    next.editor.focus();
  }

  function setState(cell, state, text) {
    cell.root.dataset.state = state;
    cell.verdict.textContent = text || "";
    cell.correct = state === "correct";
    updateScore();
  }

  function clearResult(cell) {
    cell.output.clear();
    cell.list.innerHTML = "";
    cell.list.hidden = true;
  }

  // ---------- running ----------
  function run(cell, quiet) {
    clearResult(cell);
    setState(cell, "running", "Running…");
    var srcs = cell.checks.map(function (c) { return c.src; });
    return kernel.check(D.setup, cell.editor.getValue(), srcs, {
      onStream: cell.output.append.bind(cell.output), timeoutMs: 5000,
    }).then(function (res) { render(cell, res, quiet); });
  }

  function render(cell, res, quiet) {
    if (res.interrupted) {
      cell.output.note(res.interrupted === "timeout"
        ? "Stopped after 5 seconds. Is there an infinite loop?" : "Stopped.");
      setState(cell, "wrong", "✗ Wrong");
      return;
    }
    if (res.error) {
      cell.output.error(res.error);
      setState(cell, "wrong", "✗ Wrong: your code raised an error");
      return;
    }
    if (cell.output.size) cell.output.note("(printed while running)");
    cell.list.hidden = false;
    res.checks.forEach(function (r, i) {
      var meta = cell.checks[i] || {};
      var li = el("li", r.ok ? "ok" : "fail");
      li.appendChild(el("span", "test-icon", r.ok ? "✓" : "✗"));
      var body = el("div", "check-body");
      var line = el("div", "check-line");
      line.appendChild(el("code", "check-call", r.call));
      if (r.message) {
        line.appendChild(el("span", "muted", r.got == null ? " raised " : " → "));
        line.appendChild(el("code", "check-err", r.message));
      } else if (r.got != null) {
        line.appendChild(el("span", "muted", r.inplace ? "  changed it to " : "  returned "));
        line.appendChild(el("code", "check-got", r.got));
        if (!r.ok) {
          line.appendChild(el("span", "muted", "  expected "));
          line.appendChild(el("code", "check-want", r.expected));
        }
      } else if (!r.ok) {
        line.appendChild(el("span", "muted", "  is False"));
      }
      body.appendChild(line);
      if (meta.note) body.appendChild(el("div", "check-note small muted", (meta.hidden ? "Edge case: " : "") + meta.note));
      li.appendChild(body);
      cell.list.appendChild(li);
    });
    var allOk = res.total > 0 && res.passed === res.total;
    var text = allOk ? "✓ Correct" : "✗ Wrong" + (res.total > 1 ? " (" + res.passed + " of " + res.total + " checks pass)" : "");
    setState(cell, allOk ? "correct" : "wrong", text);
    if (!quiet) maybeSolved();
  }

  function runAll() {
    var chain = Promise.resolve();
    cells.forEach(function (c) { chain = chain.then(function () { return run(c, true); }); });
    return chain.then(maybeSolved);
  }
  runAllBtn.addEventListener("click", runAll);
  stopBtn.addEventListener("click", function () { kernel.interrupt(); });

  // ---------- score ----------
  function updateScore() {
    var n = cells ? cells.filter(function (c) { return c.correct; }).length : 0;
    $("score-correct").textContent = n;
    $("score-meter").style.width = (cells && cells.length ? (100 * n / cells.length) : 0) + "%";
  }

  var reported = false;
  function maybeSolved() {
    if (reported || !cells.every(function (c) { return c.correct; })) return;
    reported = true;
    G.api(D.submitUrl, { code: joined(), passed: true }).then(function () {
      lastSaved = joined();
      if ($("solved-badge")) $("solved-badge").hidden = false;
      saveState.textContent = "All correct. Solved!";
    }).catch(function () { reported = false; });
  }

  // ---------- saving ----------
  function joined() {
    return cells.map(function (c) { return "# %% " + c.name + "\n" + c.editor.getValue().replace(/\s+$/, ""); }).join("\n\n") + "\n";
  }
  var lastSaved = joined();
  function save() {
    var code = joined();
    if (code === lastSaved) { saveState.textContent = "Saved"; return Promise.resolve(); }
    saveState.textContent = "Saving…";
    return G.api(D.saveUrl, { code: code }, code.length < 60000).then(function () {
      lastSaved = code;
      saveState.textContent = "Saved";
      saveState.classList.remove("warn");
    }).catch(function () {
      saveState.textContent = "Not saved (offline?)";
      saveState.classList.add("warn");
    });
  }
  var saveSoon = G.debounce(save, 800);
  window.addEventListener("pagehide", function () { saveSoon.flush(); });
  document.addEventListener("visibilitychange", function () { if (document.hidden) saveSoon.flush(); });

  // ---------- answers ----------
  var answers = null;
  function getAnswers() {
    return answers ? Promise.resolve(answers) : G.api(D.solutionUrl, {}).then(function (r) { answers = r.cells || {}; return answers; });
  }
  function revealAnswer(cell, a) {
    cell.answer.querySelector("code").textContent = (a[cell.name] || "").replace(/\s+$/, "");
    cell.answer.hidden = false;
    cell.root.querySelector(".show-answer").hidden = true;
  }
  function showAnswer(cell) {
    getAnswers().then(function (a) { revealAnswer(cell, a); });
  }

  // Reveal every answer at once (the button becomes "Hide all answers").
  var revealBtn = $("reveal-all"), revealed = false;
  revealBtn.addEventListener("click", function () {
    if (revealed) {
      cells.forEach(function (c) { c.answer.hidden = true; c.root.querySelector(".show-answer").hidden = false; });
      revealed = false;
      revealBtn.textContent = "Reveal all answers";
      return;
    }
    getAnswers().then(function (a) {
      cells.forEach(function (c) { revealAnswer(c, a); });
      revealed = true;
      revealBtn.textContent = "Hide all answers";
    });
  });

  // ---------- on load: re-check the cells you already wrote, so their verdicts come back ----------
  updateScore();
  kernel.ready.then(function () {
    var chain = Promise.resolve();
    cells.forEach(function (c) {
      if (c.editor.getValue().trim() !== c.starter.trim()) chain = chain.then(function () { return run(c, true); });
    });
    if (D.solved) reported = true;
  });
})();
