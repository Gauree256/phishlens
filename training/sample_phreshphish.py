import sys

import pandas as pd
import pyarrow.parquet as pq
from huggingface_hub import HfFileSystem

split = sys.argv[1]  # "train" or "test"
n_files = int(sys.argv[2])  # how many files to sample from
rows_per_file = int(sys.argv[3])  # rows to keep from each file

COLS = ["url", "label", "date", "target"]
ROOT = "phreshphish/phreshphish/"

fs = HfFileSystem()
found = fs.glob(f"datasets/{ROOT}**/*.parquet")
files = sorted(f for f in found if split in f.split(ROOT, 1)[1])
print(len(files), "files found; first:", files[:1], flush=True)

step = max(1, len(files) // n_files)
chosen = files[::step][:n_files]

parts = []
for path in chosen:
    with fs.open(path, "rb") as fh:
        pf = pq.ParquetFile(fh)
        print(path.split("/")[-1], "row groups:", pf.num_row_groups, flush=True)
        table = pf.read_row_group(0, columns=COLS)
        parts.append(table.to_pandas().head(rows_per_file))

df = pd.concat(parts, ignore_index=True)
df.to_csv(f"data/phreshphish_{split}_sample.csv", index=False)
print(df.shape)
print(df["label"].value_counts())