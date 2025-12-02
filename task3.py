from datasets import load_dataset
import pandas as pd

print("Loading pr_task_type...")
ds = load_dataset("hao-li/AIDev", "pr_task_type")["train"]

df = pd.DataFrame({
    "PRID": ds["id"],
    "PRTITLE": ds["title"],
    "PRREASON": ds["reason"],
    "PRTYPE": ds["type"],
    "CONFIDENCE": ds["confidence"],
})

df.to_csv("task3.csv", index=False, encoding="utf-8")
print("task3.csv created!")
