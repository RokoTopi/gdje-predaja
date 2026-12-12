# Testovi za provjeru pitanja (Task 3).

import sys
from pathlib import Path

# da Python nađe skripte u mapi scripts/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from build_questions import read_csv_rows  # noqa: E402
from validate_questions import validate_questions  # noqa: E402


def good_row(**changes):
    # jedan ispravan redak, a test promijeni samo ono što provjerava
    row = {
        "id": "geo-0001",
        "text": "Gdje je Mostar?",
        "placeName": "Mostar",
        "lat": "43.3438",
        "lon": "17.8078",
        "category": "geo",
        "difficulty": "1",
        "source": "",
        "verified": "true",
        "offensive": "false",
        "note": "",
    }
    row.update(changes)
    return row


def errors_for(**changes):
    valid, errors = validate_questions([good_row(**changes)])
    assert valid == []
    return errors


def test_dobar_redak_prolazi():
    valid, errors = validate_questions([good_row()])
    assert errors == []
    assert valid[0]["lat"] == 43.3438
    assert valid[0]["difficulty"] == 1
    assert valid[0]["verified"] is True
    assert "note" not in valid[0]


def test_isti_id_dvaput():
    valid, errors = validate_questions([good_row(), good_row()])
    assert len(valid) == 1
    assert errors == ["geo-0001: id: već postoji"]


def test_krivi_oblik_id():
    for bad in ("geo-1", "grad-0001", "geo0001", ""):
        assert any(": id:" in e for e in errors_for(id=bad)), bad


def test_greska_pocinje_s_id_i_poljem():
    assert errors_for(text="Gdje")[0].startswith("geo-0001: text:")


def test_duljina_teksta():
    assert errors_for(text="abcd")
    assert errors_for(text="a" * 201)
    valid, _ = validate_questions([good_row(text="a" * 200)])
    assert len(valid) == 1


def test_budimpesta_odbijena_zbog_sirine():
    errors = errors_for(lat="47.50", lon="19.04")
    assert any(": lat:" in e for e in errors)
    assert not any(": lon:" in e for e in errors)


def test_sofija_odbijena_zbog_duzine():
    errors = errors_for(lat="42.70", lon="23.32")
    assert any(": lon:" in e for e in errors)
    assert not any(": lat:" in e for e in errors)


def test_tezina_samo_1_do_3():
    for bad in ("0", "4", "", "lako"):
        assert any(": difficulty:" in e for e in errors_for(difficulty=bad)), bad


def test_pop_pitanje_treba_izvor():
    assert any(": source:" in e for e in errors_for(id="pop-0001", category="pop", source=""))


def test_izvor_mora_biti_link():
    errors = errors_for(id="pop-0001", category="pop", source="youtube")
    assert any(": source:" in e for e in errors)
    valid, errors = validate_questions([good_row(id="pop-0001", category="pop", source="https://example.com/x")])
    assert errors == []


def test_verified_true_i_false():
    valid, errors = validate_questions([good_row(verified="false")])
    assert errors == [] and valid[0]["verified"] is False
    assert any(": verified:" in e for e in errors_for(verified="da"))


def test_nepoznate_kolone_se_preskacu():
    valid, errors = validate_questions([good_row(nesto="xyz")])
    assert errors == []
    assert "nesto" not in valid[0]


def test_zarez_u_navodnicima(tmp_path):
    csv_file = tmp_path / "pitanja.csv"
    csv_file.write_text(
        "id,text,placeName,lat,lon,category,difficulty,source,verified,offensive,note\n"
        'geo-0002,"Gdje je Split, drugi grad po veličini?",Split,43.5081,16.4402,geo,1,,true,false,\n',
        encoding="utf-8",
    )
    rows = read_csv_rows(csv_file)
    assert rows[0]["text"] == "Gdje je Split, drugi grad po veličini?"
    valid, errors = validate_questions(rows)
    assert errors == [] and valid[0]["placeName"] == "Split"
