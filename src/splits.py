import numpy as np

def random_split(n, seed=42, fracs=(0.8, 0.1, 0.1)):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    a = int(fracs[0] * n)
    b = a + int(fracs[1] * n)
    return idx[:a], idx[a:b], idx[b:]