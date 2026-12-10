import { SCORE_MAX, SCORE_K_KM } from "../config.js";

// Bodovi za udaljenost: 5000 na 0 km, sve manje što si dalje.
// Negativna udaljenost ili NaN je greška u kodu, pa bacamo RangeError.
export function scoreForDistance(km) {
  if (Number.isNaN(km) || km < 0) {
    throw new RangeError(`Kriva udaljenost: ${km}`);
  }
  return Math.round(SCORE_MAX * Math.exp(-km / SCORE_K_KM));
}
