import json
import sys
from pathlib import Path

user = json.load(sys.stdin)["data"]["user"]
calendar = user["contributionsCollection"]["contributionCalendar"]
counts = [day["contributionCount"] for week in calendar["weeks"]
          for day in week["contributionDays"]]
metrics = [
    (calendar["totalContributions"], "Contributions", "#79e9df"),
    (sum(n > 0 for n in counts), "Active days", "#b79aff"),
    (max(counts), "Best day", "#ff99bc"),
    (user["repositories"]["totalCount"], "Original public repos", "#ffbd81"),
]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="140" viewBox="0 0 1000 140">',
       '<rect width="1000" height="140" fill="#101427" rx="18"/>',
       '<g text-anchor="middle" font-family="Arial,sans-serif">']
for i, (value, label, color) in enumerate(metrics):
    x = 125 + i * 250
    svg.append(f'<text x="{x}" y="70" font-size="48" font-weight="bold" fill="{color}">{value:,}</text>')
    svg.append(f'<text x="{x}" y="108" font-size="21" fill="#dedff5">{label}</text>')
svg.append('</g></svg>')
Path("stats.svg").write_text("\n".join(svg))
