"""Render the exact fetched calendar as an accessible, static GitHub profile SVG."""

import argparse
import calendar
import json
from datetime import date, timedelta
from html import escape
from pathlib import Path


PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]


def render_heatmap(data):
    days = sorted(data["days"], key=lambda item: item["date"])
    if not days:
        raise ValueError("A contribution calendar cannot be empty.")
    start = date.fromisoformat(days[0]["date"])
    end = date.fromisoformat(days[-1]["date"])
    grid_start = start - timedelta(days=(start.weekday() + 1) % 7)
    columns = (end - grid_start).days // 7 + 1
    total = sum(int(item["count"]) for item in days)
    active = sum(int(item["count"]) > 0 for item in days)
    active_label = "active day" if active == 1 else "active days"
    username = escape(data["username"])
    cell, step, left, top = 12, 17, 56, 84
    width = left + columns * step + 28
    height = 248
    range_label = f"{start.strftime('%d %b %Y')} – {end.strftime('%d %b %Y')}"
    accessible = f"{username}: {total} contributions across {active} {active_label}; {range_label}."
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
        f'<title id="title">{username} · Public GitHub activity</title>',
        f'<desc id="description">{accessible} Source: GitHub public contribution calendar.</desc>',
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="14" '
        'fill="#0d1117" stroke="#30363d"/>',
        '<style>text {font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;}</style>',
        '<text x="24" y="31" fill="#f0f6fc" font-size="16" font-weight="600">Public GitHub activity</text>',
        f'<text x="{width-24}" y="31" text-anchor="end" fill="#8b949e" font-size="11">{range_label}</text>',
        f'<text x="24" y="54" fill="#8b949e" font-size="12">'
        f'<tspan fill="#39d353" font-weight="600">{total:,}</tspan> contributions '
        f'· <tspan fill="#c9d1d9">{active}</tspan> {active_label}</text>',
    ]
    for label, row in [("Mon", 1), ("Wed", 3), ("Fri", 5)]:
        svg.append(f'<text x="24" y="{top+row*step+10}" fill="#8b949e" font-size="10">{label}</text>')

    month_columns = [(0, start.month)]
    for item in days:
        current = date.fromisoformat(item["date"])
        if current.day == 1 and current > start:
            column = (current - grid_start).days // 7
            if column - month_columns[-1][0] >= 2:
                month_columns.append((column, current.month))
    for column, month in month_columns:
        svg.append(f'<text x="{left+column*step}" y="{top-9}" fill="#8b949e" font-size="10">{calendar.month_abbr[month]}</text>')

    for item in days:
        current = date.fromisoformat(item["date"])
        offset = (current - grid_start).days
        x, y = left + (offset // 7) * step, top + (offset % 7) * step
        count, level = int(item["count"]), int(item["level"])
        if count < 0 or not 0 <= level <= 4 or ((count == 0) != (level == 0)):
            raise ValueError(f"Invalid contribution count/level for {current}.")
        label = f"{current.isoformat()}: {count} {'contribution' if count == 1 else 'contributions'}"
        svg.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" '
                   f'fill="{PALETTE[level]}" data-date="{current}" data-count="{count}">'
                   f'<title>{label}</title></rect>')

    svg.append('<text x="24" y="226" fill="#8b949e" font-size="10">Public GitHub contribution activity · Refreshed daily</text>')
    legend_x = width - 134
    svg.append(f'<text x="{legend_x-31}" y="226" fill="#8b949e" font-size="10">Less</text>')
    for i, color in enumerate(PALETTE):
        svg.append(f'<rect x="{legend_x+i*15}" y="216" width="11" height="11" rx="2" fill="{color}"/>')
    svg.append(f'<text x="{legend_x+79}" y="226" fill="#8b949e" font-size="10">More</text>')
    svg.append('</svg>')
    return "\n".join(svg) + "\n"


from collections import Counter
from urllib.request import urlopen

def public_stats():
    def get(path):
        with urlopen("https://api.github.com/" + path, timeout=12) as response:
            return json.load(response)

    repos = []
    for page in range(1, 11):
        batch = get(f"users/mehmetakifcakr/repos?per_page=100&page={page}")
        repos.extend(r for r in batch if not r["fork"] and not r["private"])
        if len(batch) < 100:
            break
    sizes = Counter()
    for repo in repos:
        if repo["language"]:
            sizes.update(get("repos/" + repo["full_name"] + "/languages"))
    return len(repos), sum(r["stargazers_count"] for r in repos), dict(sizes)

def dashboard(data, calendar_svg, stats):
    days = sorted(data["days"], key=lambda d: d["date"])
    run = best = 0
    previous = None
    for day in days:
        current = date.fromisoformat(day["date"])
        if previous and current - previous != timedelta(days=1):
            run = 0
        run = run + 1 if day["count"] else 0
        if run > best:
            best = run
            end = current
        previous = current
    span = f"{end - timedelta(days=best-1)} – {end}" if best else "No active days"
    summary = f"Longest streak in this calendar · {best} {'day' if best == 1 else 'days'} · {span}"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 574" width="1000" height="574" role="img"><title>{summary}</title>',
             '<style>text{font-family:monospace}@media(prefers-reduced-motion:no-preference){.pop{animation:pop 12s infinite both}@keyframes pop{0%,100%{opacity:.12;transform:translateY(4px)}9%,89%{opacity:1;transform:translateY(0)}}}</style>']
    def label(x, y, value, size=16, color="#edf6fa"):
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}">{escape(str(value))}</text>')

    def square(x, y, color, delay):
        parts.append(f'<rect class="pop" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="12" height="12" rx="2" fill="{color}"/>')

    mint = "#66e5ac"
    for x, width, title in [(0, 486, "Public activity"), (498, 502, "Languages by code size"), (0, 1000, summary)]:
        y, height = (226, 78) if title == summary else (0, 215)
        parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="#0d1520" rx="14"/>')
        label(x+22, y+32, title, 18, mint)
    values = [("Contributions", sum(d["count"] for d in days)), ("Active days", sum(d["count"] > 0 for d in days))]
    if stats:
        repos, stars, sizes = stats
        values += [("Repos", repos), ("Stars", stars)]
        items = Counter(sizes).most_common()
        if len(items) > 5:
            items = items[:4] + [("Other", sum(v for _, v in items[4:]))]
        cumulative = filled = 0
        for i, (name, size) in enumerate(items):
            color = [mint, "#67baff", "#ffba70", "#cb9eff", "#ff8caa"][i]
            cumulative += size
            total = sum(sizes.values())
            target = round(cumulative * 100 / total)
            for j in range(filled, target):
                square(521 + j%10*15, 48 + j//10*15, color, j*.018)
            filled = target
            label(694, 68+i*29, name[:16], 16, color)
            label(899, 68+i*29, f"{size/total:.2%}")
    else:
        label(521, 90, "GitHub language data unavailable")
    for i, (name, value) in enumerate(values):
        x = 21 + i*120
        for j in range(0 if value == 0 else max(1, round(6*value/max(v for _, v in values)))):
            for k in range(4):
                square(x+k*16, 124-j*15, mint, j*.12+i*.15)
        label(x, 166, value, 24)
        label(x, 192, name, 13, "#b9c9d8")
    for i in range(min(best, 60)):
        square(22+i*16, 274, mint, i*.12)
    parts.append(calendar_svg.replace("<svg ", '<svg x="0" y="316" ', 1))
    return "\n".join(parts) + "</svg>\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/contributions.json"))
    parser.add_argument("--output", type=Path, default=Path("contrib-heatmap.svg"))
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    try:
        stats = public_stats()
    except (OSError, ValueError, KeyError) as error:
        print(f"Public stats unavailable: {error}")
        stats = None
    rendered = dashboard(data, render_heatmap(data), stats)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(f"Created {args.output} from {data['days'][0]['date']} to {data['days'][-1]['date']}.")


if __name__ == "__main__":
    main()
