from pathlib import Path
import numpy as np

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "notes_etudiants.csv"

def load_scores(csv_path: Path = DATA_PATH) -> tuple[np.ndarray, np.ndarray]:

    data = np.genfromtxt(csv_path, delimiter=',', dtype=None, names=True, encoding='utf-8')
    noms = data['nom']
    notes = np.column_stack([data[col] for col in ("maths", "physique", "info")]).astype(float)
    if ( notes < 0 ).any() or ( notes > 20 ).any() or notes.dtype.kind != 'f' :
        print(notes.dtype)
        raise ValueError("Les notes doivent etre comprises entre 0 et 20 et etre du type float")
    else : 
        return noms, notes


noms, notes = load_scores()
print(notes)
print(noms.shape)   # (5,)
print(notes.shape)  # (5, 3)
print(notes.dtype)  # float64 (ou float32 selon ton env)
