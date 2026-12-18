import { LAUNCH_DATE } from "../config.js";

const MS_PER_DAY = 24 * 60 * 60 * 1000;

// Lokalni datum kao tekst "YYYY-MM-DD" (po satu računala, ne UTC).
export function toDateKey(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, "0");
  const d = String(date.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

// Koliko je dana prošlo od LAUNCH_DATE. Prije tog datuma je uvijek 0.
// Računamo u UTC-u da prelazak na ljetno vrijeme ne pokvari broj dana.
export function dayIndex(dateKey) {
  const [y, m, d] = dateKey.split("-").map(Number);
  const [ly, lm, ld] = LAUNCH_DATE.split("-").map(Number);
  const days = Math.round((Date.UTC(y, m - 1, d) - Date.UTC(ly, lm - 1, ld)) / MS_PER_DAY);
  return Math.max(0, days);
}

// pickDaily dolazi u sljedećem razdoblju (Task 4, vidi docs/gdje-plan.md).
