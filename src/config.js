// Sve glavne konstante igre su ovdje, da ih mijenjamo samo na jednom mjestu.

// Okvir oko bivše Jugoslavije (geografska dužina west/east, širina south/north).
export const BBOX_EXYU = Object.freeze({ west: 13.3, south: 40.8, east: 23.1, north: 46.9 });

// Koliko pitanja ima svaki dan.
export const ROUNDS_PER_DAY = 5;

// Bodovi za jedno pitanje: SCORE_MAX * e^(-km / SCORE_K_KM).
export const SCORE_MAX = 5000;
export const SCORE_K_KM = 150;

// Dan broj 1 igre (početak bete).
export const LAUNCH_DATE = "2027-04-19";

// Imena mjesta na karti dok se pogađa: "none" (ništa), "major" (samo veliki gradovi), "all" (sve).
// Kad se pokaže rješenje, uvijek je "all".
export const LABELS_MODES = Object.freeze(["none", "major", "all"]);
export const LABELS_DURING_GUESS = "major";
