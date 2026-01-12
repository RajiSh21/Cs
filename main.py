from pathlib import Path
import pandas as pd

here = Path(__file__).parent
csv_path = here / 'cybersecurity_attacks.csv'
df = pd.read_csv(csv_path)
df
