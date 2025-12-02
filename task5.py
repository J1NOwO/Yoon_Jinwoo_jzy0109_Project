import pandas as pd

# Load previous CSV files
pr = pd.read_csv("task1.csv")
task = pd.read_csv("task3.csv")

# Merge on ID = PRID
df = pr.merge(task, left_on="ID", right_on="PRID", how="left")

# Security keywords
SECURITY_KEYWORDS = [
    "race", "racy", "buffer", "overflow", "stack", "integer",
    "signedness", "underflow", "improper", "unauthenticated",
    "gain access", "permission", "cross site", "css", "xss",
    "denial service", "dos", "crash", "deadlock", "injection",
    "request forgery", "csrf", "xsrf", "forged", "security",
    "vulnerability", "vulnerable", "exploit", "attack", "bypass",
    "backdoor", "threat", "expose", "breach", "violate", "fatal",
    "blacklist", "overrun", "insecure"
]

def has_security(title, body):
    text = f"{title} {body}".lower()
    return any(keyword in text for keyword in SECURITY_KEYWORDS)

df["SECURITY"] = df.apply(lambda row: 1 if has_security(row["TITLE"], row["BODYSTRING"]) else 0, axis=1)

# Keep required columns only
final = df[["ID", "AGENTNAME", "PRTYPE", "CONFIDENCE", "SECURITY"]]
final.columns = ["ID", "AGENT", "TYPE", "CONFIDENCE", "SECURITY"]

final.to_csv("task5.csv", index=False, encoding="utf-8")
print("task5.csv created!")
