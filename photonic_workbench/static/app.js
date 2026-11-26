"use strict";

const byId = (id) => document.getElementById(id);
const specs = [
  ["pulse_width_ps", "Pulse width σ", 1, 20, 0.5, 5, "ps"],
  ["saddle_delay_ps", "Saddle delay scale", 0, 15, 0.5, 5, "ps"],
  ["common_delay_ps", "Shared timing shift", -20, 50, 1, 15, "ps"],
  ["differential_delay_ps", "Extra delay on rail 1", -25, 25, 0.5, 0, "ps"],
  ["timing_jitter_ps", "Differential timing jitter", 0, 20, 0.5, 0, "ps"],
  ["phase_deg", "Relative phase", -180, 180, 5, 0, "°"],
  ["phase_jitter_deg", "Relative phase jitter", 0, 180, 5, 0, "°"],
  ["transmission_0", "Rail 0 transmission", 0, 1, 0.01, 1, "%"],
  ["transmission_1", "Rail 1 transmission", 0, 1, 0.01, 1, "%"],
  ["mixing_deg", "Rail mixing angle", 0, 90, 1, 0, "°"],
];
const defaults = Object.fromEntries(specs.map(([key, , , , , value]) => [key, value]));
const presets = {
  ideal: {},
  differential: {differential_delay_ps: 9, timing_jitter_ps: 4},
  phase: {phase_deg: 75, phase_jitter_deg: 25},
  loss: {transmission_0: 0.92, transmission_1: 0.58},
  mixed: {differential_delay_ps: 8, timing_jitter_ps: 4, phase_deg: 35,
    phase_jitter_deg: 15, transmission_0: 0.85, transmission_1: 0.72, mixing_deg: 15},
};
const names = {saddle: "Saddle recovery", bypass: "Saddle, inverse bypassed", flat: "Matched flat"};
const percent = (value) => value === null ? "—" : (100 * value).toFixed(1) + "%";
const duration = (value) => Number(value.toFixed(2)) + " ps";
let frame = null;
let request = null;
let timer = null;

for (const [key, label, min, max, step, value] of specs) {
  const row = document.createElement("div");
  row.className = "control";
  const caption = document.createElement("label");
  caption.htmlFor = key;
  caption.textContent = label;
  const output = document.createElement("output");
  output.id = key + "_value";
  output.setAttribute("for", key);
  caption.append(output);
  const input = document.createElement("input");
  input.type = "range";
  Object.assign(input, {id: key, min, max, step, value});
  row.append(caption, input);
  byId("sliders").append(row);
}

function readInputs() {
  return Object.fromEntries(specs.map(([key, , , , , , unit]) => {
    const value = byId(key).valueAsNumber;
    byId(key + "_value").textContent = unit === "%" ? percent(value) : value + " " + unit;
    return [key, value];
  }));
}

function plot(arrivals, width) {
  const canvas = byId("pulses");
  const {width: w, height: h} = canvas.getBoundingClientRect();
  if (w <= 0 || h <= 0) return;
  const scale = window.devicePixelRatio || 1;
  canvas.width = Math.round(w * scale);
  canvas.height = Math.round(h * scale);
  const ctx = canvas.getContext("2d");
  ctx.scale(scale, scale);
  const left = 28, right = w - 16, top = 15, bottom = h - 34;
  const start = Math.min(...arrivals) - 3.2 * width;
  const end = Math.max(...arrivals) + 3.2 * width;
  const x = (time) => left + (time - start) / (end - start) * (right - left);
  ctx.font = "11px system-ui";
  ctx.textAlign = "center";
  for (let tick = 0; tick <= 4; tick++) {
    const time = start + tick * (end - start) / 4;
    ctx.strokeStyle = "#e4ecef";
    ctx.beginPath();
    ctx.moveTo(x(time), top);
    ctx.lineTo(x(time), bottom);
    ctx.stroke();
    ctx.fillStyle = "#516674";
    ctx.fillText(Number(time.toFixed(1)) + " ps", x(time), bottom + 17);
  }
  for (const [rail, center] of arrivals.entries()) {
    ctx.strokeStyle = rail === 0 ? "#087d87" : "#a64378";
    ctx.lineWidth = rail === 0 ? 3 : 2;
    ctx.setLineDash(rail === 0 ? [] : [6, 5]);
    ctx.beginPath();
    for (let index = 0; index <= 240; index++) {
      const time = start + index * (end - start) / 240;
      const intensity = Math.exp(-Math.pow((time - center) / width, 2) / 2);
      const y = bottom - intensity * (bottom - top);
      if (index === 0) ctx.moveTo(x(time), y);
      else ctx.lineTo(x(time), y);
    }
    ctx.stroke();
  }
}

function render() {
  if (!frame) return;
  const decoder = byId("decoder").value;
  const result = frame.results[decoder];
  byId("fidelity").textContent = percent(result.fidelity);
  byId("survival").textContent = percent(result.survival);
  byId("conditional").textContent = percent(result.conditional_fidelity);
  byId("rail0").textContent = duration(result.arrival_ps[0]);
  byId("rail1").textContent = duration(result.arrival_ps[1]);
  byId("chart-note").textContent = frame.parameters.mixing_deg
    ? "Normalized direct paths only. The fidelity calculation includes crossed paths and jitter."
    : "Centers use mean delay. Pulse shapes show normalized intensity before timing jitter.";
  const rows = Object.entries(names).map(([key, label]) => {
    const row = document.createElement("tr");
    if (key === decoder) row.className = "active";
    const entry = frame.results[key];
    const header = document.createElement("th");
    header.scope = "row";
    header.textContent = label;
    row.append(header);
    for (const value of [percent(entry.fidelity), duration(Math.abs(entry.arrival_ps[1] - entry.arrival_ps[0]))]) {
      const cell = document.createElement("td");
      cell.textContent = value;
      row.append(cell);
    }
    return row;
  });
  byId("comparison").replaceChildren(...rows);
  plot(result.arrival_ps, frame.parameters.pulse_width_ps);
}

function update() {
  const parameters = readInputs();
  request?.abort();
  clearTimeout(timer);
  timer = setTimeout(async () => {
    const current = new AbortController();
    request = current;
    try {
      const response = await fetch("/api/simulate", {method: "POST",
        headers: {"Content-Type": "application/json"}, body: JSON.stringify(parameters),
        signal: current.signal});
      const results = await response.json();
      if (!response.ok) throw new Error(results.error || "Simulation failed");
      frame = {results, parameters};
      byId("status").textContent = "";
      render();
    } catch (error) {
      if (error.name !== "AbortError") byId("status").textContent = error.message;
    }
  }, 75);
}

function applyPreset(preset) {
  for (const [key, value] of Object.entries({...defaults, ...presets[preset]})) {
    byId(key).value = value;
  }
  update();
}

byId("controls").addEventListener("submit", (event) => event.preventDefault());
byId("sliders").addEventListener("input", () => {
  byId("preset").value = "custom";
  update();
});
byId("preset").addEventListener("change", ({target}) => {
  if (target.value !== "custom") applyPreset(target.value);
});
byId("decoder").addEventListener("change", render);
byId("reset").addEventListener("click", () => {
  byId("preset").value = "ideal";
  byId("decoder").value = "saddle";
  applyPreset("ideal");
});
new ResizeObserver(() => {
  if (frame) plot(frame.results[byId("decoder").value].arrival_ps, frame.parameters.pulse_width_ps);
}).observe(byId("pulses"));
update();
