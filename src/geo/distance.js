// Udaljenost dviju točaka na Zemlji (haversine formula).
// Točke su objekti { lat, lon } u stupnjevima.

const EARTH_RADIUS_KM = 6371;

// stupnjevi u radijane
const toRad = (deg) => (deg * Math.PI) / 180;

export function distanceKm(a, b) {
  const dLat = toRad(b.lat - a.lat);
  const dLon = toRad(b.lon - a.lon);
  const h =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(a.lat)) * Math.cos(toRad(b.lat)) * Math.sin(dLon / 2) ** 2;
  // Math.min da zbog zaokruživanja h nikad ne bude malo veći od 1
  return 2 * EARTH_RADIUS_KM * Math.asin(Math.min(1, Math.sqrt(h)));
}
