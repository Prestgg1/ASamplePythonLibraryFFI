import ctypes
import pathlib
import sys
import rust_ops

lib_path = pathlib.Path(__file__).parent / "libmath.so"

try:
    _lib = ctypes.CDLL(str(lib_path))

    _lib.toplama.argtypes = (ctypes.c_int, ctypes.c_int)
    _lib.toplama.restype = ctypes.c_int

    def toplama(a: int, b: int) -> int:
        return _lib.toplama(a, b)
except OSError:
    def toplama(a: int, b: int) -> int:
        return a + b


def vurma(a: int, b: int) -> int:
    return rust_ops.multiply(a, b)
