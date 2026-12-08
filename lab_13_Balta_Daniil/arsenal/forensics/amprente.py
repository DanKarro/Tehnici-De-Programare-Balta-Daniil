# arsenal/forensics/amprente.py
# Unealta de forensics: tip dupa magic bytes + amprenta SHA-256, cu with peste tot.
import argparse
import hashlib
import os

# Semnaturi fixe (magic bytes) de la inceputul fisierelor.
MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


def tip(head):
    """Intoarce tipul fisierului dupa primii octeti, sau "necunoscut"."""
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    # DUPA bucla: altfel ar fi verificata doar prima semnatura.
    return "necunoscut"


def amprenta_fisier(cale):
    """Citeste fisierul binar (with il inchide singur) si intoarce o fisa."""
    with open(cale, "rb") as f:          # "rb" = octeti; with = inchis garantat
        date = f.read()
    return {
        "nume": os.path.basename(cale),
        "tip": tip(date[:8]),
        "sha256": hashlib.sha256(date).hexdigest()[:16],
    }


def scaneaza(folder):
    """Amprenteaza fiecare fisier din folder (in ordine alfabetica)."""
    rez = []
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            rez.append(amprenta_fisier(cale))
    return rez


def amprente_lenes(folder):
    """OPTIONAL: generator. Produce cate o fisa, la cerere, fara sa tina tot in memorie."""
    for nume in sorted(os.listdir(folder)):
        cale = os.path.join(folder, nume)
        if os.path.isfile(cale):
            yield amprenta_fisier(cale)   # produce unul, apoi se opreste


def main():
    parser = argparse.ArgumentParser(
        description="Scaneaza un folder: tip (magic bytes) si amprenta SHA-256 pentru fiecare fisier."
    )
    parser.add_argument("folder", help="folderul cu probele de examinat")
    args = parser.parse_args()
    for fisa in scaneaza(args.folder):
        print(f"{fisa['nume']:14} {fisa['tip']:11} {fisa['sha256']}")


if __name__ == "__main__":
    main()
