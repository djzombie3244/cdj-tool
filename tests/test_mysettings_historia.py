"""My Settings (pliki MYSETTING*.DAT), kolory cue w PCO2 i historia grania z export.pdb."""
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "cdjtool"))

import edytor  # noqa: E402
import gen_dat  # noqa: E402
import mysettings  # noqa: E402
import pdb_writer as pw  # noqa: E402


def test_wzorce_maja_poprawne_sumy_kontrolne():
    for plik, dane in mysettings.WZORCE.items():
        assert mysettings.poprawny(plik, dane), plik
    assert mysettings.zbuduj({}) == mysettings.WZORCE


def test_zmiana_ustawienia_i_odczyt():
    pliki = mysettings.zbuduj({"PLAY MODE": "CONTINUE", "QUANTIZE BEAT VALUE": "1/8", "BEAT JUMP BEAT VALUE": "32",
                               "CROSSFADER CURVE": "CONSTANT"})
    for plik, dane in pliki.items():
        assert mysettings.poprawny(plik, dane), plik
        assert len(dane) == len(mysettings.WZORCE[plik])
    w = mysettings.odczytaj_bajty(pliki)
    assert (w["PLAY MODE"], w["QUANTIZE BEAT VALUE"], w["BEAT JUMP BEAT VALUE"], w["CROSSFADER CURVE"]) == \
        ("CONTINUE", "1/8", "32", "CONSTANT")
    assert w["MASTER TEMPO"] == mysettings.domyslne()["MASTER TEMPO"]
    # bajt PLAY MODE: 0x80 = CONTINUE (dane od 104. bajtu, pole 23)
    assert pliki["MYSETTING.DAT"][104 + 23] == 0x80


def test_zle_ustawienie_odrzucone():
    for zle in ({"PLAY MODE": "LOOP"}, {"NIE MA": "ON"}):
        try:
            mysettings.zbuduj(zle)
        except ValueError:
            continue
        raise AssertionError(zle)


def test_zapis_na_pendrive_zachowuje_inne_pola(tmp_path):
    mysettings.zapisz(str(tmp_path), {"MASTER TEMPO": "ON"})
    mysettings.zapisz(str(tmp_path), {"PLAY MODE": "CONTINUE"})
    w, sa = mysettings.czytaj(str(tmp_path))
    assert sa and w["MASTER TEMPO"] == "ON" and w["PLAY MODE"] == "CONTINUE"
    assert sorted(os.listdir(tmp_path / "PIONEER")) == sorted(mysettings.WZORCE)


def _ext(*tagi):
    dane = bytes.fromhex("504d41490000001c00000000" "00000001000100000001000000000000") + b"".join(tagi)
    return dane[:8] + struct.pack(">I", len(dane)) + dane[12:]


def test_kolory_cue_z_roli_i_jawne():
    hot = gen_dat.tag_pco2(1, [(1, 1000, "Start"), (2, 5000, "Drop", "blue"), (3, 6000, "Drop", "")])
    pam = gen_dat.tag_pco2(0, [(0, 7000, "Break"), (0, 8000, "Cue")])
    assert hot == edytor.tag_pco2(1, [(1, 1000, "Start"), (2, 5000, "Drop", "blue"), (3, 6000, "Drop", "")])
    k = edytor.czytaj_kolory(_ext(hot, pam))
    assert k == {"h1": "green", "h2": "blue", "m7000": "aqua"}
    # hot cue bez koloru: kod 0 i bajty 1A FF 00 jak w eksporcie rekordboxa
    wpis3 = hot[0x14:]
    for _ in range(2):
        wpis3 = wpis3[struct.unpack(">I", wpis3[8:12])[0]:]
    dl_kom = struct.unpack(">I", wpis3[0x28:0x2C])[0]
    assert wpis3[0x2C + dl_kom:0x30 + dl_kom] == b"\x00\x1a\xff\x00"


def test_historia_z_bazy():
    wzor = open(os.path.join(os.path.dirname(pw.__file__), "wzorzec", "export.pdb"), "rb").read()
    assert pw.czytaj_historie(wzor) == []
    sesje = [{"nazwa": "HISTORY 001", "utwory": [{"artysta": "A", "tytul": "T;1", "bpm": 124.0, "sciezka": "/a.mp3"}]}]
    txt, csv = pw.historia_jako_tekst(sesje)
    assert txt.startswith("HISTORY 001\n 1. A - T;1")
    assert csv.splitlines()[1] == 'HISTORY 001;1;A;"T;1";124.00;/a.mp3'
