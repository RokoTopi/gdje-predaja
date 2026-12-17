import { test, assertEqual } from "./assert.js";
import { toDateKey, dayIndex } from "../src/game/daily.js";

// new Date(godina, mjesec, dan, sat, minuta): mjeseci idu od 0, pa je 3 travanj
test("toDateKey uzima lokalni datum i kasno navečer", () => {
  assertEqual(toDateKey(new Date(2027, 3, 19, 23, 59)), "2027-04-19");
});
test("toDateKey dodaje nule ispred", () => {
  assertEqual(toDateKey(new Date(2027, 0, 5, 8, 0)), "2027-01-05");
});
test("prvi dan igre je dan 0", () => assertEqual(dayIndex("2027-04-19"), 0));
test("dva dana poslije je dan 2", () => assertEqual(dayIndex("2027-04-21"), 2));
test("prije prvog dana je isto 0", () => assertEqual(dayIndex("2027-04-01"), 0));
test("mjesec dana poslije je dan 30", () => assertEqual(dayIndex("2027-05-19"), 30));
