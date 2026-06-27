import numpy as np

def pow_mul(mat: np.ndarray, exp: int, mod: int = 1, dtype: float = object):
    res = np.eye(*mat.shape, dtype=dtype)

    while exp:
        if exp & 1:
            res = res @ mat % mod
        mat = mat @ mat % mod
        exp >>= 1

    return res


# 不会