from datasets import load_dataset
import pandas as pd
import re

print("Loading pr_commit_details...")
ds = load_dataset("hao-li/AIDev", "pr_commit_details")["train"]

def clean_patch(text):
    if text is None:
        return ""
    t = text.replace("\n", "\\n")
    t = re.sub(r"[^\x00-\x7F]+", "", t)
    return t

df = pd.DataFrame({
    "PRID": ds["pr_id"],
    "PRSHA": ds["sha"],
    "PRCOMMITMESSAGE": ds["message"],
    "PRFILE": ds["filename"],
    "PRSTATUS": ds["status"],
    "PRADDS": ds["additions"],
    "PRDELSS": ds["deletions"],
    "PRCHANGECOUNT": ds["changes"],
    "PRDIFF": [clean_patch(p) for p in ds["patch"]],
})

df.to_csv("task4.csv", index=False, encoding="utf-8")
print("task4.csv created!")
