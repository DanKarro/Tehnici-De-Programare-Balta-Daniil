# OPTIONAL: generatorul da exact aceleasi fise ca scaneaza(), dar la cerere.
import os
import types

from arsenal.forensics.amprente import amprente_lenes, scaneaza

PROBE = os.path.join(os.path.dirname(__file__), "probe")


def test_lenes_la_fel_ca_scaneaza():
    gen = amprente_lenes(PROBE)
    assert isinstance(gen, types.GeneratorType)   # nu e o lista: se calculeaza pe masura
    assert list(gen) == scaneaza(PROBE)
