"""Render aggregate counts from GitHub's profile contribution calendar."""

import json
import sys

response = json.load(sys.stdin)
if response.get("errors"):
    raise ValueError("Incomplete GitHub response")
calendar = response["data"]["user"]["contributionsCollection"]
total = calendar["contributionCalendar"]["totalContributions"]
private = calendar["restrictedContributionsCount"]
if not 0 <= private <= total:
    raise ValueError("Inconsistent contribution counts")

# The calendar total already includes the private contributions shared on the profile.
public = total - private
print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="536" height="138" viewBox="0 0 536 138" role="img" aria-labelledby="title">
  <title id="title">{total:,} contributions in the last year, {public:,} public and {private:,} private</title>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; fill: #1f2328; }}
    .label {{ font-size: 14px; fill: #59636e; }}
    .rule {{ stroke: #d1d9e0; }}
    .panel {{ fill: #fff; }}
    @media (prefers-color-scheme: dark) {{
      text {{ fill: #f0f6fc; }}
      .label {{ fill: #9198a1; }}
      .rule {{ stroke: #3d444d; }}
      .panel {{ fill: #0d1117; }}
    }}
  </style>
  <rect class="panel rule" x=".5" y=".5" width="535" height="137" rx="10"/>
  <g fill="#2da44e">
    <rect x="24" y="21" width="7" height="7" rx="1.5" opacity=".45"/>
    <rect x="33" y="21" width="7" height="7" rx="1.5"/>
    <rect x="24" y="30" width="7" height="7" rx="1.5"/>
    <rect x="33" y="30" width="7" height="7" rx="1.5" opacity=".7"/>
  </g>
  <text x="50" y="35" font-size="17" font-weight="600">Contributions in the last year</text>
  <path class="rule" d="M187 57v58 M357 57v58"/>
  <g font-size="28" font-weight="600">
    <text x="24" y="86">{total:,}</text>
    <text x="210" y="86">{public:,}</text>
    <text x="380" y="86">{private:,}</text>
  </g>
  <text class="label" x="24" y="112">Total</text>
  <text class="label" x="210" y="112">Public</text>
  <text class="label" x="380" y="112">Private</text>
</svg>''')
