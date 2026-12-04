import { test, assertEqual } from "./assert.js";
import {
  BBOX_EXYU,
  ROUNDS_PER_DAY,
  SCORE_MAX,
  SCORE_K_KM,
  LAUNCH_DATE,
  LABELS_DURING_GUESS,
} from "../src/config.js";

// Ako netko slučajno promijeni konstantu, ovi testovi padnu.
test("5 rundi dnevno", () => assertEqual(ROUNDS_PER_DAY, 5));
test("faktor bodova je 150 km", () => assertEqual(SCORE_K_KM, 150));
test("najviše 5000 bodova", () => assertEqual(SCORE_MAX, 5000));
test("okvir karte je kao u planu", () => {
  assertEqual(BBOX_EXYU.west, 13.3);
  assertEqual(BBOX_EXYU.south, 40.8);
  assertEqual(BBOX_EXYU.east, 23.1);
  assertEqual(BBOX_EXYU.north, 46.9);
});
test("prvi dan igre je početak bete", () => assertEqual(LAUNCH_DATE, "2027-04-19"));
test("dok se pogađa vide se samo veliki gradovi", () => assertEqual(LABELS_DURING_GUESS, "major"));
