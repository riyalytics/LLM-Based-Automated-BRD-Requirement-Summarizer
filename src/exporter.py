import json
import pandas as pd


def export_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def export_csv(data, file_path):
    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
