
from mypythonlib.core import toplama, vurma


def test_toplama():
    assert toplama(2, 3) == 5


def test_vurma():
    assert vurma(2, 3) == 6