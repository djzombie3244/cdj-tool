"""My Settings na pendrive: pliki PIONEER/MYSETTING.DAT, MYSETTING2.DAT, DJMMYSETTING.DAT i DEVSETTING.DAT.

Odtwarzacz (CDJ-2000 z modem RaftTone 1.2+, NXS2, CDJ-3000) wczytuje z nich ustawienia UTILITY: PLAY MODE,
HOT CUE AUTO LOAD, QUANTIZE, MASTER TEMPO itd. Uklad plikow (little endian): naglowek 104 B (dlugosc napisow 0x60,
marka, "rekordbox", wersja, dlugosc danych), dane, stopka: CRC16/XMODEM (u16) + 2 bajty zer. Suma kontrolna obejmuje
same dane, a w DJMMYSETTING.DAT caly plik przed stopka. Wartosci to wyliczenia od 0x80.
Wzorce bajtowe pochodza z eksportu rekordboxa 7.2 (ustawienia domyslne); opis pol: pyrekordbox (MIT) i rekordcrate.
"""
import os
import struct

WZORCE = {
    "MYSETTING.DAT": bytes.fromhex(
        "6000000050494f4e4545520000000000000000000000000000000000000000000000000072656b6f7264626f7800000000000000"
        "00000000000000000000000000000000302e3030310000000000000000000000000000000000000000000000000000002800"
        "000078563412020000008183818881018281810101018280808180818000008100008181818081800000487a0000"),
    "MYSETTING2.DAT": bytes.fromhex(
        "6000000050494f4e4545520000000000000000000000000000000000000000000000000072656b6f7264626f7800000000000000"
        "00000000000000000000000000000000302e3030310000000000000000000000000000000000000000000000000000002800"
        "0000818083838180800000008081850000000000000000000000000000000000000000000000000000007a9c0000"),
    "DJMMYSETTING.DAT": bytes.fromhex(
        "6000000050696f6e656572444a000000000000000000000000000000000000000000000072656b6f7264626f7800000000000000"
        "00000000000000000000000000000000312e3030300000000000000000000000000000000000000000000000000000003400"
        "000078563412010000002000000081828080818180818080858280808284818100000000000000000000000000000000000000"
        "000000b0070000"),
    "DEVSETTING.DAT": bytes.fromhex(
        "6000000050494f4e45455220444a0000000000000000000000000000000000000000000072656b6f7264626f7800000000000000"
        "00000000000000000000000000000000372e322e313900000000000000000000000000000000000000000000000000002000"
        "00007856341201000000010101010101010102000000000000000000000000000000ac700000"),
}
NAGLOWEK = 104


def _wartosci(*nazwy, od=0x80):
    return {n: od + i for i, n in enumerate(nazwy)}


_WL = ("OFF", "ON")
# nazwa: (plik, przesuniecie w danych, {wartosc: bajt}); nazwy i wartosci jak w UTILITY odtwarzacza
POLA = {
    "PLAY MODE": ("MYSETTING.DAT", 23, _wartosci("CONTINUE", "SINGLE")),
    "HOT CUE AUTO LOAD": ("MYSETTING.DAT", 25, _wartosci("OFF", "ON", "rekordbox SETTING")),
    "HOT CUE COLOR": ("MYSETTING.DAT", 26, _wartosci(*_WL)),
    "QUANTIZE": ("MYSETTING.DAT", 10, _wartosci(*_WL)),
    "QUANTIZE BEAT VALUE": ("MYSETTING.DAT", 24, _wartosci("1", "1/2", "1/4", "1/8")),
    "SYNC": ("MYSETTING.DAT", 22, _wartosci(*_WL)),
    "MASTER TEMPO": ("MYSETTING.DAT", 35, _wartosci(*_WL)),
    "TEMPO RANGE": ("MYSETTING.DAT", 36, _wartosci("±6%", "±10%", "±16%", "WIDE")),
    "PHASE METER": ("MYSETTING.DAT", 37, _wartosci("TYPE 1", "TYPE 2")),
    "AUTO CUE": ("MYSETTING.DAT", 34, _wartosci(*_WL)),
    "AUTO CUE LEVEL": ("MYSETTING.DAT", 11, _wartosci("-36dB", "-42dB", "-48dB", "-54dB", "-60dB", "-66dB",
                                                       "-72dB", "-78dB", "MEMORY")),
    "TIME MODE": ("MYSETTING.DAT", 32, _wartosci("ELAPSED", "REMAIN")),
    "JOG MODE": ("MYSETTING.DAT", 33, _wartosci("CDJ", "VINYL")),
    "NEEDLE LOCK": ("MYSETTING.DAT", 29, _wartosci("UNLOCK", "LOCK")),
    "EJECT/LOAD LOCK": ("MYSETTING.DAT", 21, _wartosci("UNLOCK", "LOCK")),
    "SLIP FLASHING": ("MYSETTING.DAT", 16, _wartosci(*_WL)),
    "ON AIR DISPLAY": ("MYSETTING.DAT", 8, _wartosci(*_WL)),
    "LCD BRIGHTNESS": ("MYSETTING.DAT", 9, _wartosci("1", "2", "3", "4", "5", od=0x81)),
    "JOG RING BRIGHTNESS": ("MYSETTING.DAT", 14, _wartosci("OFF", "DARK", "BRIGHT")),
    "JOG RING INDICATOR": ("MYSETTING.DAT", 15, _wartosci(*_WL)),
    "DISC SLOT ILLUMINATION": ("MYSETTING.DAT", 20, _wartosci("OFF", "DARK", "BRIGHT")),
    "LANGUAGE": ("MYSETTING.DAT", 12, _wartosci("English", "French", "German", "Italian", "Dutch", "Spanish",
                                                 "Russian", "Korean", "Chinese (simplified)", "Chinese (traditional)",
                                                 "Japanese", "Portuguese", "Swedish", "Czech", "Hungarian", "Danish",
                                                 "Greek", "Turkish", od=0x81)),
    "BEAT JUMP BEAT VALUE": ("MYSETTING2.DAT", 12, _wartosci("1/2", "1", "2", "4", "8", "16", "32", "64")),
    "VINYL SPEED ADJUST": ("MYSETTING2.DAT", 0, _wartosci("TOUCH & RELEASE", "TOUCH", "RELEASE")),
    "CROSSFADER CURVE": ("DJMMYSETTING.DAT", 13, _wartosci("CONSTANT", "SLOW CUT", "FAST CUT")),
    "CH FADER CURVE": ("DJMMYSETTING.DAT", 12, _wartosci("STEEP TOP", "LINEAR", "STEEP BOTTOM")),
    "BEAT FX QUANTIZE": ("DJMMYSETTING.DAT", 16, _wartosci(*_WL)),
    "HEADPHONES MONO SPLIT": ("DJMMYSETTING.DAT", 15, _wartosci("STEREO", "MONO SPLIT")),
    "MIC LOW CUT": ("DJMMYSETTING.DAT", 17, _wartosci(*_WL)),
}


def crc16_xmodem(dane):
    c = 0
    for b in dane:
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
    return c


def _z_suma(plik, dane):
    """Plik z poprawiona suma kontrolna w stopce."""
    b = bytearray(dane)
    zakres = b[:-4] if plik == "DJMMYSETTING.DAT" else b[NAGLOWEK:-4]
    struct.pack_into("<H", b, len(b) - 4, crc16_xmodem(zakres))
    return bytes(b)


def poprawny(plik, dane):
    """Czy plik ma uklad i sume kontrolna, ktora przyjmie odtwarzacz."""
    if plik not in WZORCE or len(dane) != len(WZORCE[plik]) or dane[:4] != b"\x60\x00\x00\x00":
        return False
    return _z_suma(plik, dane) == dane


def domyslne():
    return odczytaj_bajty({})


def odczytaj_bajty(pliki):
    """{nazwa pola: wartosc} z bajtow plikow ({plik: bajty}); brakujace albo nieznane wartosci jak w rekordboxie."""
    wyn = {}
    for nazwa, (plik, o, mapa) in POLA.items():
        dane = pliki.get(plik) if poprawny(plik, pliki.get(plik) or b"") else WZORCE[plik]
        odwr = {v: k for k, v in mapa.items()}
        b = dane[NAGLOWEK + o]
        wyn[nazwa] = odwr.get(b, odwr.get(WZORCE[plik][NAGLOWEK + o]))
    return wyn


def zbuduj(ustawienia, istniejace=None):
    """{plik: bajty} dla czterech plikow. ustawienia: {nazwa pola: wartosc}; pola pominiete zostaja jak w
    istniejacych plikach (gdy sa poprawne) albo jak w rekordboxie."""
    istniejace = istniejace or {}
    pliki = {p: bytearray(istniejace[p] if poprawny(p, istniejace.get(p) or b"") else w) for p, w in WZORCE.items()}
    for nazwa, wartosc in (ustawienia or {}).items():
        if nazwa not in POLA:
            raise ValueError("Nieznane ustawienie: %s" % nazwa)
        plik, o, mapa = POLA[nazwa]
        if wartosc not in mapa:
            raise ValueError("Nieznana wartość %s dla %s" % (wartosc, nazwa))
        pliki[plik][NAGLOWEK + o] = mapa[wartosc]
    return {p: _z_suma(p, bytes(b)) for p, b in pliki.items()}


def _pioneer(root):
    return os.path.join(root, "PIONEER")


def czytaj(root):
    """Aktualne ustawienia z pendrive'a: (wartosci, czy_sa_pliki)."""
    pliki = {}
    for p in WZORCE:
        try:
            with open(os.path.join(_pioneer(root), p), "rb") as fh:
                pliki[p] = fh.read()
        except OSError:
            pass
    return odczytaj_bajty(pliki), any(poprawny(p, d) for p, d in pliki.items())


def zapisz(root, ustawienia):
    """Zapisuje cztery pliki My Settings w PIONEER na pendrive (zapis przez plik tymczasowy)."""
    istn = {}
    for p in WZORCE:
        try:
            with open(os.path.join(_pioneer(root), p), "rb") as fh:
                istn[p] = fh.read()
        except OSError:
            pass
    pliki = zbuduj(ustawienia, istn)
    os.makedirs(_pioneer(root), exist_ok=True)
    for p, dane in pliki.items():
        cel = os.path.join(_pioneer(root), p)
        tmp = cel + ".tmp"
        with open(tmp, "wb") as fh:
            fh.write(dane)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, cel)
    return sorted(pliki)
