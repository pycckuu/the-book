/* Sliders and drawings for the two models of Chapter 8. Without this script the page shows
   the chapter's own figures and text, so nothing here is needed to follow the argument. */
(function () {
  "use strict";
  const {oxygen, methane, SLAB, COLUMN} = window.chapter8;
  const russian = document.documentElement.lang.startsWith("ru");
  const t = russian ? {
    reset: "Вернуть как в главе", depthCm: "глубина, cm",
    oxygen: {
      title: "Попробуйте сами: одна кривая, два разных ила",
      k: "Как быстро расходуется кислород, k", D: "Как быстро он диффундирует, Dₛ",
      axis: "кислород в поровой воде, μM",
      flux: "Кислорода поступает в ил", left: "Остаётся у дна слоя, 3 cm", 
      doubleK: "Удвоить k из главы", doubleD: "Удвоить Dₛ из главы",
      say: (f, c) => `В ил поступает ${f} mmol кислорода на квадратный метр в сутки. На глубине 3 cm остаётся ${c} μM.`,
    },
    methane: {
      title: "Попробуйте сами: сдвиньте границу",
      supply: "Поступление углерода", oxidation: "Метан окисляется в осадке",
      axis: "концентрация в поровой воде, mmol/L", so4: "сульфат", ch4: "метан", near: "метана почти нет",
      equal: z => `равны на ${z} cm`, cross: "Концентрации равны", at: z => `на ${z} cm`, none: "нигде до 4 m",
      escape: "Метана уходит в воду", share: "Доля от образовавшегося",
      say: (z, e, p) => (z ? `Концентрации равны на глубине ${z} cm. ` : "Сульфата больше, чем метана, на всех четырёх метрах. ") + `В воду выходит ${e} mmol метана с квадратного метра в год. Это ${p} % всего образовавшегося метана.`,
    },
    units: {supply: "mol/m² в год", flux: "mmol/m² в сутки", escape: "mmol/m² в год"},
  } : {
    reset: "Back to the chapter's values", depthCm: "depth, cm",
    oxygen: {
      title: "Try it: one curve, two different muds",
      k: "How fast oxygen is used, k", D: "How fast it diffuses, Dₛ",
      axis: "oxygen in porewater, μM",
      flux: "Oxygen entering the mud", left: "Left at the sealed bottom, 3 cm", 
      doubleK: "Double the chapter's k", doubleD: "Double the chapter's Dₛ",
      say: (f, c) => `Oxygen enters the mud at ${f} mmol per square meter per day. ${c} μM is left at 3 cm.`,
    },
    methane: {
      title: "Try it: move the boundary",
      supply: "Supply of carbon", oxidation: "Methane is oxidized in the sediment",
      axis: "concentration in porewater, mmol/L", so4: "sulfate", ch4: "methane", near: "methane near zero",
      equal: z => `equal at ${z} cm`, cross: "Equal at", at: z => `${z} cm`, none: "nowhere in 4 m",
      escape: "Methane reaching the water", share: "Share of the methane made",
      say: (z, e, p) => (z ? `The concentrations are equal at ${z} cm. ` : "Sulfate stays above methane through all four meters. ") + `${e} mmol of methane per square meter reaches the water each year, ${p} percent of what is made.`,
    },
    units: {supply: "mol/m² per year", flux: "mmol/m² per day", escape: "mmol/m² per year"},
  };

  const NS = "http://www.w3.org/2000/svg";
  const el = (name, attributes = {}, text) => {
    const node = document.createElement(name);
    for (const [k, v] of Object.entries(attributes)) node.setAttribute(k, v);
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const digits = (v, n = 2) => {
    const s = v >= 10 ** n ? String(Math.round(v)) : v.toPrecision(n);
    return s.includes("e") ? v.toFixed(3) : s;
  };
  const power = v => {
    const e = Math.floor(Math.log10(v) + 1e-9), up = String(-e).replace(/\d/g, d => "⁰¹²³⁴⁵⁶⁷⁸⁹"[d]);
    return `${(v / 10 ** e).toFixed(1)} × 10⁻${up}`;
  };

  /* A plot with zero at the top left: value to the right, depth downward. */
  function plot(box, {xMax, xTicks, yMax, yTicks, xLabel, yLabel}) {
    const W = Math.max(260, box.clientWidth), H = Math.round(Math.min(400, Math.max(300, W * 0.85)));
    const left = 46, right = 12, top = 46, bottom = 8;
    const X = v => left + v / xMax * (W - left - right), Y = z => top + z / yMax * (H - top - bottom);
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.setAttribute("aria-hidden", "true");
    const add = (name, attributes, text) => {
      const node = document.createElementNS(NS, name);
      for (const [k, v] of Object.entries(attributes)) node.setAttribute(k, v);
      if (text !== undefined) node.textContent = text;
      svg.append(node);
      return node;
    };
    for (const v of xTicks) {
      add("line", {x1: X(v), x2: X(v), y1: top, y2: H - bottom, class: "grid"});
      add("text", {x: X(v), y: top - 8, class: "tick", "text-anchor": "middle"}, v);
    }
    for (const z of yTicks) {
      add("line", {x1: left, x2: W - right, y1: Y(z), y2: Y(z), class: "grid"});
      add("text", {x: left - 7, y: Y(z) + 4, class: "tick", "text-anchor": "end"}, z);
    }
    add("text", {x: (left + W - right) / 2, y: 14, class: "axis", "text-anchor": "middle"}, xLabel);
    add("text", {x: 12, y: (top + H - bottom) / 2, class: "axis", "text-anchor": "middle",
                 transform: `rotate(-90 12 ${(top + H - bottom) / 2})`}, yLabel);
    const line = (zs, vs, name) => add("path", {class: name,
      d: zs.map((z, i) => `${i ? "L" : "M"}${X(vs[i]).toFixed(1)} ${Y(z).toFixed(1)}`).join("")});
    return {svg, add, line, X, Y, W, left, right, show: () => box.replaceChildren(svg)};
  }

  /* Controls on one side, drawing on the other, results in words and numbers below. */
  function panel(host, words, {sliders, toggle, extra, results, draw}) {
    host.replaceChildren();
    host.append(el("p", {class: "model-title"}, words.title));
    const body = el("div", {class: "model-body"}), controls = el("div", {class: "model-controls"});
    const picture = el("div", {class: "model-plot"}), numbers = el("dl", {class: "model-results"});
    const side = el("div");
    const spoken = el("p", {class: "visually-hidden", role: "status"});
    const inputs = {}, state = {};
    const set = (name, value) => { inputs[name].value = value; };
    for (const s of sliders) {
      const id = `${host.id}-${s.name}`, row = el("div", {class: "model-row"}), value = el("span", {class: "model-value"});
      const input = el("input", {type: "range", id, min: s.min, max: s.max, step: s.step, value: s.start});
      row.append(el("label", {for: id}, s.label), value, input);
      controls.append(row);
      inputs[s.name] = input;
      s.output = value;
    }
    if (toggle) {
      const label = el("label", {class: "model-check"}), input = el("input", {type: "checkbox"});
      input.checked = true;
      label.append(input, el("span", {}, toggle.label));
      controls.append(label);
      inputs[toggle.name] = input;
    }
    const buttons = el("div", {class: "model-buttons"});
    const button = (text, action) => {
      const b = el("button", {type: "button"}, text);
      b.addEventListener("click", () => { action(); update(); speak(); });
      buttons.append(b);
    };
    for (const e of extra || []) button(e.label, () => e.action(set));
    button(t.reset, () => {
      sliders.forEach(s => set(s.name, s.start));
      if (toggle) inputs[toggle.name].checked = true;
    });
    controls.append(buttons);
    const cells = results.map(name => {
      const pair = el("div"), value = el("dd");
      pair.append(el("dt", {}, name), value);
      numbers.append(pair);
      return value;
    });
    side.append(picture, numbers);
    body.append(side, controls);
    host.append(body, spoken);
    let sentence = "";
    const speak = () => { spoken.textContent = sentence; };
    function update() {
      for (const s of sliders) {
        state[s.name] = s.value ? s.value(+inputs[s.name].value) : +inputs[s.name].value;
        s.output.textContent = s.format(state[s.name]);
        inputs[s.name].setAttribute("aria-valuetext", s.output.textContent);
      }
      if (toggle) state[toggle.name] = inputs[toggle.name].checked;
      const out = draw(picture, state);
      out.values.forEach((v, i) => { cells[i].textContent = v; });
      sentence = out.sentence;
    }
    controls.addEventListener("input", update);
    controls.addEventListener("change", speak);
    let width = 0;
    new ResizeObserver(() => {
      if (picture.clientWidth !== width) { width = picture.clientWidth; update(); }
    }).observe(picture);
    update();
  }

  const START = {k: 1e-5, D: 1e-9, C0: 0.2};
  const MIDDLE = {supply: 1, decay: 1e-3, oxidation: true};

  const views = {
    oxygen(host) {
      const w = t.oxygen, cm = Array.from({length: 121}, (_, i) => i * 100 * SLAB / 120);
      const curve = r => cm.map(z => 1000 * r.at(z / 100));
      const reference = curve(oxygen(START));
      panel(host, w, {
        sliders: [
          {name: "k", label: w.k, min: -3, max: 3, step: 0.125, start: 0, value: v => 1e-5 * 2 ** v, format: v => `${power(v)} 1/s`},
          {name: "D", label: w.D, min: -2, max: 1, step: 0.125, start: 0, value: v => 1e-9 * 2 ** v, format: v => `${power(v)} m²/s`},
        ],
        extra: [{label: w.doubleK, action: set => set("k", 1)}, {label: w.doubleD, action: set => set("D", 1)}],
        results: [w.flux, w.left],
        draw(box, state) {
          const r = oxygen({...state, C0: START.C0}), values = curve(r);
          const p = plot(box, {xMax: 210, xTicks: [0, 50, 100, 150, 200], yMax: 3, yTicks: [0, 1, 2, 3], xLabel: w.axis, yLabel: t.depthCm});
          p.add("path", {class: "area o2", d: cm.map((z, i) => `${i ? "L" : "M"}${p.X(values[i]).toFixed(1)} ${p.Y(z).toFixed(1)}`).join("") + `L${p.X(0)} ${p.Y(3)}L${p.X(0)} ${p.Y(0)}Z`});
          p.line(cm, reference, "ghost");
          p.line(cm, values, "curve o2");
          p.show();
          const flux = digits(r.flux, 3), rest = digits(1000 * r.at(SLAB));
          return {values: [`${flux} ${t.units.flux}`, `${rest} μM`], sentence: w.say(flux, rest)};
        },
      });
    },

    methane(host) {
      const w = t.methane, reference = methane(MIDDLE);
      panel(host, w, {
        sliders: [
          {name: "supply", label: w.supply, min: 0.25, max: 2, step: 0.05, start: 1, format: v => `${v.toFixed(2)} ${t.units.supply}`},
        ],
        toggle: {name: "oxidation", label: w.oxidation},
        results: [w.cross, w.escape, w.share],
        draw(box, state) {
          const r = methane({...MIDDLE, ...state}), z = [0, ...r.depth], s = [28, ...r.sulfate], m = [0, ...r.methane];
          const p = plot(box, {xMax: 42, xTicks: [0, 10, 20, 30, 40], yMax: COLUMN, yTicks: [0, 100, 200, 300, 400], xLabel: w.axis, yLabel: t.depthCm});
          p.line([0, ...reference.depth], [28, ...reference.sulfate], "ghost");
          p.line([0, ...reference.depth], [0, ...reference.methane], "ghost");
          p.line(z, s, "curve so4");
          p.line(z, m, "curve ch4");
          const at = (v, d) => v[z.findIndex(x => x >= d)];
          const cross = r.crossing === null ? null : digits(r.crossing);
          if (cross) {
            p.add("line", {class: "level", x1: p.left, x2: p.W - p.right, y1: p.Y(r.crossing), y2: p.Y(r.crossing)});
            p.add("text", {class: "note", x: p.W - p.right - 2, y: p.Y(r.crossing) + 15, "text-anchor": "end"}, w.equal(cross));
          }
          const zs = cross ? r.crossing * 0.4 : 90;
          p.add("text", {class: "name so4", x: p.X(at(s, zs)) + 8, y: p.Y(zs) + 4}, w.so4);
          const top = Math.max(...m), low = top < 1, right = top > 28;
          p.add("text", {class: "name ch4", x: p.X(at(m, 375)) + (right ? -8 : 8), y: p.Y(375) + 4, "text-anchor": right ? "end" : "start"}, low ? w.near : w.ch4);
          p.show();
          const escape = digits(r.escaping), share = digits(100 * r.escaping / r.made);
          return {values: [cross ? w.at(cross) : w.none, `${escape} ${t.units.escape}`, `${share} %`], sentence: w.say(cross, escape, share)};
        },
      });
    },
  };

  for (const host of document.querySelectorAll("[data-model]")) views[host.dataset.model](host);
})();
