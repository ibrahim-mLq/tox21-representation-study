import numpy as np
from rdkit import Chem
from rdkit.Chem import rdFingerprintGenerator


def featurise(smiles, radius=2, fp_size=2048):
    gen = rdFingerprintGenerator.GetMorganGenerator(radius=radius, fpSize=fp_size)
    X, keep = [], []
    for i, s in enumerate(smiles):
        mol = Chem.MolFromSmiles(s)
        if mol is None:
            continue
        X.append(np.array(gen.GetFingerprint(mol), dtype=np.uint8))
        keep.append(i)
    return np.array(X), np.array(keep)


