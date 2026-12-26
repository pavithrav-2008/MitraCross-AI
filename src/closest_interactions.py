
import pandas as pd

df = pd.read_csv("output/conflict_events.csv")

if df.empty:
    print("No close interactions found.")
    raise SystemExit

result = df.sort_values(
    "distance_pixels"
).head(15)

print("\nTOP 15 CLOSEST INTERACTIONS\n")

print(result[
    [
        "timestamp",
        "person_id",
        "motorcycle_id",
        "distance_pixels"
    ]
].to_string(index=False))

result.to_csv(
    "output/closest_interactions.csv",
    index=False
)

print("\nSaved to output/closest_interactions.csv")
