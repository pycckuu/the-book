// Compare the browser models of Chapter 8 with the chapter's numbers and the saved
// PorousMediaLab results. Run: node --test scripts/test_interactive.cjs
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const {oxygen, methane} = require("../sources/interactive/ch8-models.js");

const DATA = path.join(__dirname, "../sources/figures/data");
const near = (value, expected, share, label) =>
  assert.ok(Math.abs(value - expected) <= share * Math.abs(expected), `${label}: ${value}, expected ${expected}`);

const summary = {};
const [head, ...rows] = fs.readFileSync(path.join(DATA, "ch8_coupled_summary.csv"), "utf8").trim().split("\n")
  .map(line => line.match(/("[^"]*"|[^,]*)(,|$)/g).map(v => v.replace(/,$/, "").replace(/"/g, "")));
head.slice(1).forEach((name, i) => name && (summary[name] = Object.fromEntries(rows.map(r => [r[0], r[i + 1]]))));
const profiles = fs.readFileSync(path.join(DATA, "ch8_coupled_profiles.csv"), "utf8").trim().split("\n").slice(1)
  .map(line => line.match(/^(?:"([^"]*)"|([^,]*)),([^,]*),([^,]*),([^,]*)$/))
  .map(m => ({name: m[1] || m[2], z: +m[3], so4: +m[4], ch4: +m[5]}));

const CASES = {
  "half supply": {supply: 0.5, decay: 1e-3, oxidation: true},
  "reference": {supply: 1, decay: 1e-3, oxidation: true},
  "double supply": {supply: 2, decay: 1e-3, oxidation: true},
  "reference, no methane oxidation": {supply: 1, decay: 1e-3, oxidation: false},
  "reference, twice the decay rate": {supply: 1, decay: 2e-3, oxidation: true},
};

test("oxygen gives the numbers printed in the chapter", () => {
  const r = oxygen({k: 1e-5, D: 1e-9, C0: 0.2});
  near(r.ell, 0.01, 1e-9, "length");
  near(r.flux, 1.376, 1e-3, "flux");
  near(r.at(0.03) * 1000, 19.87, 1e-3, "bottom");
});

test("doubling diffusivity and consumption keeps the profile and doubles the flux", () => {
  const a = oxygen({k: 1e-5, D: 1e-9, C0: 0.2}), b = oxygen({k: 2e-5, D: 2e-9, C0: 0.2});
  for (const x of [0, 0.01, 0.03]) near(b.at(x), a.at(x), 1e-12, "profile");
  near(b.flux, 2 * a.flux, 1e-12, "flux");
});

for (const [name, setting] of Object.entries(CASES)) {
  test(`sulfate and methane agree with PorousMediaLab: ${name}`, () => {
    const r = methane(setting), saved = summary[name];
    assert.ok(r.converged);
    if (saved.crossing_cm) near(r.crossing, +saved.crossing_cm, 0.01, "crossing");
    else assert.equal(r.crossing, null);
    near(r.made, +saved.methane_made_mmol_m2_yr, 0.03, "made");
    near(r.escaping, +saved.methane_escaping_mmol_m2_yr, 0.01, "escaping");
    const at = (values, z) => {
      const i = Math.max(1, r.depth.findIndex(d => d >= z));
      const w = (z - r.depth[i - 1]) / (r.depth[i] - r.depth[i - 1]);
      return values[i - 1] + w * (values[i] - values[i - 1]);
    };
    const points = profiles.filter(p => p.name === name && p.z < 398);
    assert.ok(points.length > 100);
    for (const p of points) {                      // within 2 % of the 28 mM in seawater
      assert.ok(Math.abs(at(r.sulfate, p.z) - p.so4) < 0.56, `sulfate at ${p.z} cm`);
      assert.ok(Math.abs(at(r.methane, p.z) - p.ch4) < 0.56, `methane at ${p.z} cm`);
    }
  });
}

test("every slider position converges and closes the methane balance", () => {
  for (let i = 5; i <= 40; i++) {
    for (const oxidation of [true, false]) {
      const r = methane({supply: i / 20, decay: 1e-3, oxidation});
      assert.ok(r.converged);
      near(r.oxidized + r.escaping + r.buried, r.made, 1e-6, `balance at ${i / 20}`);
    }
  }
});
