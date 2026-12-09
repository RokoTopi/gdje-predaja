import { test, assertEqual, assert, assertThrows } from "./assert.js";
import { scoreForDistance } from "../src/game/scoring.js";

test("0 km daje 5000", () => assertEqual(scoreForDistance(0), 5000));
test("150 km daje 1839", () => assertEqual(scoreForDistance(150), 1839));
test("2000 km daje 0", () => assertEqual(scoreForDistance(2000), 0));
test("što dalje, to manje bodova", () => assert(scoreForDistance(10) > scoreForDistance(11)));
test("negativna udaljenost baca RangeError", () => assertThrows(() => scoreForDistance(-1), RangeError));
test("NaN baca RangeError", () => assertThrows(() => scoreForDistance(NaN), RangeError));
