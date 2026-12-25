/* The two models of Chapter 8 that readers can change: equations only, no page code. */
(function (root) {
  "use strict";

  // Oxygen: steady first-order uptake in a slab with a sealed bottom. SI units, porewater basis.
  const SLAB = 0.03, POROSITY = 0.8, DAY = 86400;

  function oxygen({k, D, C0}) {
    const ell = Math.sqrt(D / k), bottom = Math.cosh(SLAB / ell);
    const at = x => C0 * Math.cosh((SLAB - x) / ell) / bottom;
    return {ell, at, flux: POROSITY * D * C0 / ell * Math.tanh(SLAB / ell) * 1000 * DAY};   // mmol/m2/day
  }

  // Sulfate and methane: the steady state of sources/figures/ch8_coupled_model.py, with its
  // parameters. Lengths in cm, time in years, concentrations in mmol/L of porewater.
  const YEAR = 3.156e7, TORTUOSITY2 = 1 - Math.log(POROSITY ** 2);
  const D_SO4 = 0.56e-5 * YEAR / TORTUOSITY2, D_CH4 = 0.87e-5 * YEAR / TORTUOSITY2;
  const BURIAL = 0.1, COLUMN = 400, SEAWATER = 28, K_SO4 = 1.6, K_AOM = 10;

  // Cells grow from 0.1 cm: methane bends within the first centimetre of mud.
  const faces = [0];
  for (let h = 0.1; faces[faces.length - 1] + 1.5 * h < COLUMN; h = Math.min(h * 1.03, 3)) {
    faces.push(faces[faces.length - 1] + h);
  }
  faces.push(COLUMN);
  const N = faces.length - 1;
  const size = faces.slice(1).map((f, i) => f - faces[i]);
  const depth = size.map((h, i) => faces[i] + h / 2);
  const exchange = D => depth.map((z, i) => D / (i ? z - depth[i - 1] : z));    // cm/yr through the upper face
  const gS = exchange(D_SO4), gM = exchange(D_CH4);

  function methane({supply, decay, oxidation}) {                                // mol C/m2/yr, 1/yr, true or false
    const kA = oxidation ? K_AOM : 0;
    // Carbon decaying in each cell, umol per cm3 of porewater per year.
    const left = faces.map(z => supply * 100 * Math.exp(-decay * z / BURIAL));
    const carbon = size.map((h, i) => (left[i] - left[i + 1]) / h / POROSITY);
    let s = depth.map(z => SEAWATER * Math.exp(-z / 50)), m = depth.map(z => 1 - Math.exp(-z / 50));
    let dt = 1, converged = false;
    // Implicit time steps that grow until they are Newton steps for the steady state.
    for (let step = 0; step < 300 && !converged; step++) {
      const U = [], V = [];
      for (let i = 0; i < N; i++) {                                             // forward elimination, 2 x 2 blocks
        const h = size[i], short = K_SO4 / (K_SO4 + s[i]), slope = -short * short / K_SO4;
        const belowS = i < N - 1 ? gS[i + 1] : 0, belowM = i < N - 1 ? gM[i + 1] : 0;
        const aom = kA * s[i] * m[i];
        const inS = (gS[i] + BURIAL) / h, inM = (gM[i] + BURIAL) / h;
        const outS = (gS[i] + belowS + BURIAL) / h, outM = (gM[i] + belowM + BURIAL) / h;
        let f = inS * (i ? s[i - 1] : SEAWATER) - outS * s[i] + (belowS ? belowS / h * s[i + 1] : 0)
                - carbon[i] * (1 - short) / 2 - aom;
        let g = inM * (i ? m[i - 1] : 0) - outM * m[i] + (belowM ? belowM / h * m[i + 1] : 0)
                + carbon[i] * short / 2 - aom;
        const both = -carbon[i] * slope / 2 + kA * m[i];
        let a = 1 / dt + outS + both, b = kA * s[i], c = both, d = 1 / dt + outM + kA * s[i];
        if (i) {
          const u = U[i - 1], v = V[i - 1];
          a -= inS * u[0]; b -= inS * u[1]; c -= inM * u[2]; d -= inM * u[3];
          f += inS * v[0]; g += inM * v[1];
        }
        const det = a * d - b * c, p = belowS / h / det, q = belowM / h / det;
        U.push([d * p, -b * q, -c * p, a * q]);
        V.push([(d * f - b * g) / det, (a * g - c * f) / det]);
      }
      let ds = 0, dm = 0, change = 0;
      for (let i = N - 1; i >= 0; i--) {                                        // back substitution
        const u = U[i], v = V[i];
        [ds, dm] = [v[0] + u[0] * ds + u[1] * dm, v[1] + u[2] * ds + u[3] * dm];
        const ns = Math.max(0, s[i] + ds), nm = Math.max(0, m[i] + dm);
        change = Math.max(change, Math.abs(ns - s[i]), Math.abs(nm - m[i]));
        s[i] = ns; m[i] = nm;
      }
      converged = change < 1e-7 && dt > 1e6;
      if (change <= 5) dt = Math.min(dt * (change < 1 ? 4 : 1.6), 1e12);
    }
    // Yearly amounts per square metre of sea floor, mmol.
    const made = 10 * POROSITY * carbon.reduce((t, r, i) => t + r * size[i] * K_SO4 / (K_SO4 + s[i]) / 2, 0);
    const oxidized = 10 * POROSITY * kA * s.reduce((t, v, i) => t + v * m[i] * size[i], 0);
    const escaping = 10 * POROSITY * gM[0] * m[0];
    const buried = 10 * POROSITY * BURIAL * m[N - 1];
    const i = m.findIndex((v, j) => v > s[j]);
    const gap = j => s[j] - m[j];
    const crossing = i > 0 ? depth[i - 1] + (depth[i] - depth[i - 1]) * gap(i - 1) / (gap(i - 1) - gap(i)) : null;
    return {depth, sulfate: s, methane: m, crossing, made, oxidized, escaping, buried, converged};
  }

  const api = {oxygen, methane, SLAB, COLUMN};
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.chapter8 = api;
})(typeof self === "object" ? self : globalThis);
