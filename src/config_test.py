import json
with open("./config/thresholds.json", "r") as file:
    thresholds = json.load(file)

from analyzer.health import analyze_usage
result = analyze_usage(
    87,
    thresholds["warning"],
    thresholds["critical"]
)
print(result)
print(thresholds)
print(thresholds["warning"])
print(thresholds["critical"])
