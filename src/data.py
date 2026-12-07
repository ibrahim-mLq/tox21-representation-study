import gzip, io, requests, pandas as pd
from pathlib import Path

URL = "https://raw.githubusercontent.com/deepchem/deepchem/master/datasets/tox21.csv.gz"
RAW = Path("data/tox21.csv")

TASKS = ['NR-AR','NR-AR-LBD','NR-AhR','NR-Aromatase','NR-ER','NR-ER-LBD',
         'NR-PPAR-gamma','SR-ARE','SR-ATAD5','SR-HSE','SR-MMP','SR-p53']

def load():
    if not RAW.exists():
        RAW.parent.mkdir(exist_ok=True)
        r = requests.get(URL, timeout=60); r.raise_for_status()
        with gzip.open(io.BytesIO(r.content), 'rt') as f:
            RAW.write_text(f.read(), encoding='utf-8')
    return pd.read_csv(RAW)

def get_task(df, task):
    sub = df[['smiles', task]].dropna().reset_index(drop=True)
    return sub['smiles'].tolist(), sub[task].astype(int).to_numpy()