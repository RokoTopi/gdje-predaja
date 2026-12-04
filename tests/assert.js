// Naš mali alat za JS testove u pregledniku (bez npm-a).

const tests = [];

// Samo prijavi test, pokreće se kasnije u runRegistered.
export function test(name, fn) {
  tests.push({ name, fn });
}

export function assert(cond, msg = "uvjet nije ispunjen") {
  if (!cond) throw new Error(msg);
}

// Object.is umjesto === da i NaN bude jednak NaN.
export function assertEqual(actual, expected, msg = "") {
  if (!Object.is(actual, expected)) {
    throw new Error(`${msg} očekivano ${JSON.stringify(expected)}, dobiveno ${JSON.stringify(actual)}`.trim());
  }
}

// Za decimalne brojeve: prolazi ako je razlika najviše tol.
export function assertClose(actual, expected, tol, msg = "") {
  if (!(Math.abs(actual - expected) <= tol)) {
    throw new Error(`${msg} očekivano ${expected} ±${tol}, dobiveno ${actual}`.trim());
  }
}

// Provjeri da fn baci grešku zadanog tipa.
export function assertThrows(fn, errorType = Error, msgPart = "") {
  try {
    fn();
  } catch (e) {
    if (!(e instanceof errorType)) throw new Error(`očekivan ${errorType.name}, dobiven ${e && e.name}`);
    if (msgPart && !String(e.message).includes(msgPart)) {
      throw new Error(`poruka bi trebala sadržavati "${msgPart}", a glasi "${e.message}"`);
    }
    return;
  }
  throw new Error(`${errorType.name} nije bačen`);
}

// Pokreni sve prijavljene testove i isprazni listu.
export async function runRegistered(file) {
  const results = [];
  for (const t of tests.splice(0)) {
    try {
      await t.fn();
      results.push({ file, name: t.name, ok: true });
    } catch (e) {
      results.push({ file, name: t.name, ok: false, error: String(e && e.message) });
    }
  }
  return results;
}
