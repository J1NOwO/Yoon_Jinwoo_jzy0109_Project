from datasets import load_dataset
import pandas as pd

print("Loading all_pull_request...")
ds = load_dataset("hao-li/AIDev", "all_pull_request")["train"]

df = pd.DataFrame({
    "TITLE": ds["title"],
    "ID": ds["id"],
    "AGENTNAME": ds["agent"],
    "BODYSTRING": ds["body"],
    "REPOID": ds["repo_id"],
    "REPOURL": ds["repo_url"],
})

df.to_csv("task1.csv", index=False, encoding="utf-8")
print("task1.csv created!")
