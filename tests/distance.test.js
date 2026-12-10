import { test, assertEqual, assertClose, assert } from "./assert.js";
import { distanceKm } from "../src/geo/distance.js";

test("ista točka je 0 km", () => {
  const p = { lat: 45.815, lon: 15.982 };
  assertEqual(distanceKm(p, p), 0);
});
test("1 stupanj dužine na ekvatoru je oko 111.19 km", () => {
  assertClose(distanceKm({ lat: 0, lon: 0 }, { lat: 0, lon: 1 }), 111.19, 0.1);
});
test("Zagreb - Beograd je između 360 i 375 km", () => {
  const d = distanceKm({ lat: 45.815, lon: 15.982 }, { lat: 44.787, lon: 20.449 });
  assert(d >= 360 && d <= 375, `dobiveno ${d}`);
});
