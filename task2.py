from datasets import load_dataset
import pandas as pd

print("Loading all_repository...")
ds = load_dataset("hao-li/AIDev", "all_repository")["train"]

df = pd.DataFrame({
    "REPOID": ds["id"],
    "LANG": ds["language"],
    "STARS": ds["stars"],
    "REPOURL": ds["url"],
})

df.to_csv("task2.csv", index=False, encoding="utf-8")
print("task2.csv created!")
