# Laborator 13 - with si pytest (rezolvare)

    arsenal/forensics/amprente.py        Lab A: tip (magic bytes), amprenta cu with "rb", scanare, argparse
    arsenal/forensics/test_amprente.py   Lab A: 3 teste
    arsenal/forensics/test_optional_lenes.py   optional: generator cu yield
    reparare/amprente.py                 Lab B: unealta reparata (3 greseli), testele neatinse

Rulare (din radacina):
    python -m arsenal.forensics.amprente arsenal/forensics/probe
    python -m pytest -q arsenal/forensics/test_amprente.py
    cd reparare && python -m pytest -q

## ATENTIE: raport.pdf
In start_S13.zip lipseste probe/raport.pdf (si reparare/probe/raport.pdf), desi fisa si testele cer 4 probe.
Fisierele raport.pdf din acest depozit sunt INLOCUITORI (incep cu %PDF) puse ca testele sa poata rula;
amprenta lor (6cb8dbfcbdf8705d) difera de cea din fisa (9023842e09242e5d).
Inainte de predare: inlocuieste ambele raport.pdf cu originalul din sectiunea sesiunii de pe ELSE.
