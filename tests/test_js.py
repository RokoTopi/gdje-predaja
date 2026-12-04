# Da obični "pytest" pokrene i JS testove.

from run_js_tests import run_js_tests


def test_browser_js_tests_pass():
    results = run_js_tests()
    assert results, "nijedan JS test se nije pokrenuo"
    failed = [f"{r['file']} > {r['name']}: {r.get('error')}" for r in results if not r["ok"]]
    assert not failed, "\n".join(failed)
