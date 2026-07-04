from pathlib import Path
from analysis.rs_ranking import RSRanking

# Create reports folder if it doesn't exist
Path("reports").mkdir(parents=True, exist_ok=True)

rs = RSRanking()

df = rs.build("data/raw")

print(df)

output_file = Path("reports") / "rs_ranking.csv"

df.to_csv(output_file, index=False)

print(f"\nRS Ranking saved successfully.")
print(f"Saved at: {output_file.resolve()}")