import numpy as np
import random
from collections import defaultdict
from rdkit.Chem.Scaffolds import MurckoScaffold


def random_split(n, seed=42, fracs=(0.8, 0.1, 0.1)):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    a = int(fracs[0] * n)
    b = a + int(fracs[1] * n)
    return idx[:a], idx[a:b], idx[b:]


def scaffold_of(smi):
    return MurckoScaffold.MurckoScaffoldSmiles(smiles=smi, includeChirality=False)

def scaffold_split(smiles, seed=42, fracs=(0.8, 0.1, 0.1)):
    groups = defaultdict(list)
    for i,s in enumerate(smiles):
        groups[scaffold_of(s)].append(i)

    n = len(smiles)
    n_train, n_valid = int(fracs[0] * n), int(fracs[1] * n)


    #train big scaffold groups first, then randomly shuffle the rest
    big = sorted([g for g in groups.values() if len(g) > n_valid / 2], key=len, reverse=True)
    small = [g for g in groups.values() if len(g) <= n_valid / 2]
    random.Random(seed).shuffle(small)

    train, valid, test = [], [], []
    for g in big + small:
        if len(train) + len(g) <= n_train:
            train += g
        elif len(valid) + len(g) <= n_valid:
            valid += g
        else:
            test += g

    return np.array(train), np.array(valid), np.array(test)

