"""Gera os cards de atividade com dados reais do GitHub.

Roda todo dia no GitHub Actions (.github/workflows/stats.yml), só com a
biblioteca padrão. Localmente:

    GH_TOKEN=... GH_USER=LucasLevingston python profile/gen_stats.py

O token padrão do Actions enxerga os dados públicos. Para contar também os
repositórios privados, crie o secret METRICS_TOKEN com um token pessoal
(escopos repo e read:user).
"""

import json
import math
import os
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone

from theme import (FAINT, SKY, SOFT, TEXT, W, esc, frame, prompt, rule, save,
                   text)

LEVELS = {"NONE": "#161C28", "FIRST_QUARTILE": "#17337F", "SECOND_QUARTILE": "#2450C8",
          "THIRD_QUARTILE": "#3B86F0", "FOURTH_QUARTILE": "#6CC4FF"}
LANG_COLORS = ["#2F5FE8", "#4DB5FF", "#1E40AF", "#8FD0FF", "#6366F1", "#0EA5E9", "#A9C4F5", "#475569"]
# Fora do gráfico: arquivos de configuração e Java (que não faz parte da stack do perfil).
SKIP_LANGS = {"Java", "HCL", "Dockerfile", "Makefile", "Shell", "Batchfile", "PowerShell", "Procfile"}
MONTHS = "jan fev mar abr mai jun jul ago set out nov dez".split()
WEEKDAYS = "domingo segunda terça quarta quinta sexta sábado".split()


def query(token, body, **variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": body, "variables": variables}).encode(),
        {"Authorization": f"bearer {token}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        sys.exit(f"Erro da API do GitHub: {payload['errors']}")
    return payload["data"]["user"]


def fetch(token, login):
    user = query(token, """query($login: String!) { user(login: $login) {
      createdAt
      contributionsCollection { contributionCalendar { totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } } } }
      repositories(ownerAffiliations: OWNER, isFork: false, first: 100) { totalCount
        nodes { isPrivate languages(first: 12, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } } } } } } }""", login=login)
    years = range(int(user["createdAt"][:4]), datetime.now(timezone.utc).year + 1)
    fields = " ".join(
        f'y{y}: contributionsCollection(from: "{y}-01-01T00:00:00Z", to: "{y}-12-31T23:59:59Z") {{ totalCommitContributions }}'
        for y in years)
    per_year = query(token, f"query($login: String!) {{ user(login: $login) {{ {fields} }} }}", login=login)
    user["commits"] = sum(item["totalCommitContributions"] for item in per_year.values())
    return user


def number(value):
    return f"{value:,}".replace(",", ".")


def decimal(value):
    return f"{value:.1f}".replace(".", ",")


def stats_card(user, days):
    repos = user["repositories"]
    private = sum(r["isPrivate"] for r in repos["nodes"])
    cells = [
        (number(user["contributionsCollection"]["contributionCalendar"]["totalContributions"]), "contribuições em 12 meses"),
        (number(user["commits"]), "commits no total"),
        (number(repos["totalCount"]), f"repositórios ({private} privados)" if private else "repositórios públicos"),
        (number(sum(d["contributionCount"] > 0 for d in days)), "dias ativos em 12 meses"),
    ]
    col, body = (W - 48) / 4, frame(W, 150)
    for i, (value, label) in enumerate(cells):
        x = 24 + (i + .5) * col
        body += text(x, 72, value, 34, "url(#g)", 700, "middle") + text(x, 98, label, 13, SOFT, anchor="middle")
        body += rule(24 + i * col, 34, 1, 62, .1) if i else ""
    today = datetime.now(timezone(timedelta(hours=-3))).strftime("%d/%m/%Y")
    scope = "inclui repositórios privados" if private else "dados públicos"
    body += text(W / 2, 132, f"{scope} · atualizado em {today}", 11, FAINT, anchor="middle", mono=True)
    save("stats.svg", W, 150, ", ".join(f"{v} {l}" for v, l in cells), body)


def langs_card(user):
    sizes = Counter()
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            if edge["node"]["name"] not in SKIP_LANGS:
                sizes[edge["node"]["name"]] += edge["size"]
    total = sum(sizes.values()) or 1
    langs = [(name, size / total * 100) for name, size in sizes.most_common(7)]
    rest = 100 - sum(pct for _, pct in langs)
    if langs and rest > .05:
        langs.append(("Outras", rest))
    span, x, bar, legend = W - 64, 32, "", ""
    for i, (name, pct) in enumerate(langs):
        width = span * pct / 100
        bar += f'<rect x="{x:.1f}" y="58" width="{max(width - 2, 1):.1f}" height="12" fill="{LANG_COLORS[i]}"/>'
        x += width
        lx, ly = 32 + i % 4 * span / 4, 104 + i // 4 * 30
        legend += (f'<circle cx="{lx + 5:g}" cy="{ly - 5}" r="5" fill="{LANG_COLORS[i]}"/>'
                   f'<text x="{lx + 18:g}" y="{ly}" font-size="14" fill="{TEXT}">{esc(name)}'
                   f'<tspan class="m" dx="8" font-size="12" fill="{FAINT}">{decimal(pct)}%</tspan></text>')
    save("langs.svg", W, 170, "Linguagens mais usadas: " + ", ".join(f"{n} {decimal(p)}%" for n, p in langs),
         frame(W, 170) + prompt(32, 40, "linguagens mais usadas")
         + f'<clipPath id="k"><rect x="32" y="58" width="{span}" height="12" rx="6"/></clipPath>'
         + f'<g clip-path="url(#k)">{bar}</g>' + legend)


def heatmap_card(weeks, total):
    step, cell, oy = 15, 12, 66
    h, ox = oy + 7 * step + 46, (W - len(weeks) * step + 3) / 2 + 12
    body = frame(W, h) + prompt(32, 34, f"{number(total)} contribuições no último ano")
    months = [int(week[0]["date"][5:7]) - 1 for week in weeks]
    for i, week in enumerate(weeks):
        starts = i == 0 or months[i] != months[i - 1]
        # Só escreve o mês que tem espaço: pelo menos três semanas à frente.
        if starts and months[i:i + 3] == [months[i]] * 3:
            body += text(ox + i * step, oy - 10, MONTHS[months[i]], 11.5, FAINT)
        for day in week:
            body += (f'<rect x="{ox + i * step:g}" y="{oy + day["weekday"] * step}" width="{cell}" height="{cell}" '
                     f'rx="2.5" fill="{LEVELS[day["contributionLevel"]]}"/>')
    for row, label in ((1, "seg"), (3, "qua"), (5, "sex")):
        body += text(ox - 8, oy + row * step + 10, label, 10.5, FAINT, anchor="end")
    lx, ly = W - 150, h - 30
    body += text(lx - 6, ly + 10, "menos", 11, FAINT, anchor="end") + text(lx + 5 * step + 3, ly + 10, "mais", 11, FAINT)
    for i, color in enumerate(LEVELS.values()):
        body += f'<rect x="{lx + i * step}" y="{ly}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"/>'
    save("heatmap.svg", W, h, f"Mapa de contribuições: {total} no último ano", body)


def shade(color, factor):
    return "#" + "".join(f"{min(255, int(int(color[i:i + 2], 16) * factor)):02x}" for i in (1, 3, 5))


def heatmap_3d_card(weeks, days):
    h, peak = 300, max((d["contributionCount"] for d in days), default=0) or 1

    def project(week, day, z=0.0):
        return f"{40 + week * 10.8 + day * 6.6:.1f},{240 - week * 2.2 + day * 5 - z:.1f}"

    # Do fundo para a frente, para os blocos da frente cobrirem os de trás.
    blocks = sorted(((i, d) for i, week in enumerate(weeks) for d in week),
                    key=lambda b: b[1]["weekday"] - .61 * b[0])
    body = frame(W, h) + prompt(32, 34, "último ano em 3D · altura = contribuições do dia")
    for i, day in blocks:
        count, color, row = day["contributionCount"], LEVELS[day["contributionLevel"]], day["weekday"]
        z = 2 + (74 * math.sqrt(count / peak) if count else 0)
        a, b, c, d = (i + .1, row + .1), (i + .9, row + .1), (i + .9, row + .9), (i + .1, row + .9)
        faces = [(((*a, z), (*d, z), d, a), .55), (((*d, z), (*c, z), c, d), .75),
                 (((*a, z), (*b, z), (*c, z), (*d, z)), 1.1)]
        for points, light in faces:
            body += f'<polygon points="{" ".join(project(*p) for p in points)}" fill="{shade(color, light)}"/>'

    active = [d for d in days if d["contributionCount"]]
    by_weekday = Counter()
    for d in active:
        by_weekday[d["weekday"]] += d["contributionCount"]
    best = max(days, key=lambda d: d["contributionCount"])
    average = sum(d["contributionCount"] for d in active) / max(len(active), 1)
    facts = [
        (number(best["contributionCount"]), f"no melhor dia ({best['date'][8:]}/{best['date'][5:7]})"),
        (str(sum(any(d["contributionCount"] for d in w) for w in weeks)), "semanas com atividade"),
        (decimal(average), "por dia ativo, em média"),
        (WEEKDAYS[by_weekday.most_common(1)[0][0]] if by_weekday else "-", "dia mais produtivo"),
    ]
    x = 706
    body += rule(x - 22, 66, 1, 190)
    for i, (value, label) in enumerate(facts):
        body += text(x, 90 + i * 52, value, 24, SKY, 700) + text(x, 110 + i * 52, label, 12.5, SOFT)
    save("heatmap-3d.svg", W, h, "Contribuições em 3D: " + ", ".join(f"{v} {l}" for v, l in facts), body)


def main():
    token, login = os.environ.get("GH_TOKEN"), os.environ.get("GH_USER", "LucasLevingston")
    if not token:
        sys.exit("Defina GH_TOKEN com um token do GitHub.")
    user = fetch(token, login)
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = [w["contributionDays"] for w in calendar["weeks"]]
    days = [d for w in weeks for d in w]
    stats_card(user, days)
    langs_card(user)
    heatmap_card(weeks, calendar["totalContributions"])
    heatmap_3d_card(weeks, days)


if __name__ == "__main__":
    main()
