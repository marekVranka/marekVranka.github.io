#!/usr/bin/env python3
"""Build index.html from publications.json + the content below."""
import html, json, os, re
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
PUBS = json.load(open(os.path.join(ROOT, "publications.json"), encoding="utf-8"))
try:
    META = json.load(open(os.path.join(ROOT, "meta.json"), encoding="utf-8"))
except Exception:
    META = {"updated": date.today().isoformat()}

TOPICS = {"honesty":"Dishonesty & Ethics","moral":"Moral Psychology","security":"Nuclear & Security",
          "openscience":"Open Science & Replication","climate":"Climate Change","health":"Health & COVID-19",
          "jdm":"Judgment & Decision-Making","social":"Social Psychology"}
METHODS = {"experiment":"Experiment","survey":"Survey","field":"Field experiment",
           "multilab":"Multi-lab / RRR","crossnational":"Cross-national","meta":"Meta-analysis"}
UPDATED = date.fromisoformat(META["updated"]).strftime("%d %B %Y").lstrip("0")

STRAND_COLORS = {"honesty":"#8c1933","moral":"#b8562f","security":"#00102e","openscience":"#2e6f5e",
                 "climate":"#4a7c3f","health":"#7a3b6b","jdm":"#c2953b","social":"#5a6b7d"}

NAME = "Marek Vranka"
ROLE = "Social psychologist"
INST = "Faculty of Social Sciences, Charles University"

# The longer texts are in texts.md, one part under each "# " heading (Marek edits them in Word).
def read_texts():
    parts = re.split(r"^# (.+)$", open(os.path.join(ROOT, "texts.md"), encoding="utf-8").read(), flags=re.M)
    return {h.strip(): t.strip() for h, t in zip(parts[1::2], parts[2::2])}

TEXTS = read_texts()

# News, talks, interviews and events come from activities.md; how to add a row is written there.
def read_activities():
    lines = [l.strip() for l in open(os.path.join(ROOT, "activities.md"), encoding="utf-8") if l.startswith("|")]
    cells = [[c.strip() for c in l[1:-1].split("|")] for l in lines]
    items = [dict(zip(cells[0], r)) for r in cells[2:] if len(r) == len(cells[0])]
    if len(items) != len(cells) - 2:
        raise SystemExit("activities.md: a row has a wrong number of cells")
    return sorted(items, key=lambda a: a["date"], reverse=True)

ACTIVITIES = read_activities()
NEWS_SHOWN = 6   # the rest is folded under "Older news"

def when(d):
    return date.fromisoformat((d + "-01")[:10]).strftime("%b %Y") if len(d) > 4 else d

def link(url, text):
    out = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return '<a href="%s"%s>%s</a>' % (url, out, text)

def md(t):
    """[words](address) becomes a link"""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: link(m[2], m[1]), t)

def news_text(a):
    return re.sub(r"\[([^\]]+)\]", lambda m: link(a["link"], m[1]) if a["link"] else m[1], md(a["news"]))

def listed(kind):
    return [(when(a["date"]), link(a["link"], a["what"]) if a["link"] else a["what"], a["where"])
            for a in ACTIVITIES if a["kind"] == kind]

NEWS = [(when(a["date"]), news_text(a)) for a in ACTIVITIES if a["news"]]

EDU = [("2025","PhD, Social Psychology","Faculty of Arts, Charles University; supervisors Prof. Lenka Šulová &amp; Doc. Ilona Gillernová"),
       ("2014","MSc, Corporate Economics &amp; Management","Prague University of Economics and Business (minor: Behavioral Economics)"),
       ("2012","MA, Psychology","Faculty of Arts, Charles University")]
POS = [("2027","JSPS Postdoctoral Fellow (short-term)","[Waseda University](https://www.waseda.jp/top/en/), Tokyo; host [Prof. Atsushi Tago](https://a-tago.github.io/)"),
       ("2018 –","Researcher","[Peace Research Center Prague](https://www.prcprague.cz/), Charles University"),
       ("2016 –","Researcher &amp; Lecturer","[Faculty of Social Sciences](https://fsv.cuni.cz/en), Charles University"),
       ("2013 –","Founder and head","[Prague Laboratory for Experimental Social Sciences](https://www.pless.cz/) (PLESS)"),
       ("2017 – 2024","Researcher; Head of CEVYZ Lab (2020–24)","[Prague University of Economics and Business](https://www.vse.cz/english/)"),
       ("2018 – 2021","Deputy Head of Department","Faculty of Social Sciences, Charles University"),
       ("2016 – 2019","Researcher","National Institute of Mental Health, Klecany"),
       ("2015 – 2016","Erasmus+ research stay","[Faculty of Psychology](https://psychologie.univie.ac.at/en/), University of Vienna"),
       ("2012 – 2020","Lecturer","Faculty of Arts, Charles University"),
       ("2012 – 2013","Lecturer","Faculty of Economics, Prague University of Economics and Business")]
# Grants, awards and committees: the confirmed rows of CV/RECORD.md
GRANTS = [("2025 –","[MICROCODE: Microfoundations of Collective Defence](https://www.prcprague.cz/microcode-erc)","ERC Starting Grant (PI [Michal Smetana](https://www.prcprague.cz/michal-smetana)), team member"),
          ("2025 –","[INTERFER: Foreign interference in the context of geopolitical and technological change](https://science.fsv.cuni.cz/en/project/foreign-interference-in-the-context-of-geopolitical-and-technological-change-interfer/)","OP Jan Ámos Komenský, team member"),
          ("2022 – 2025","Experimental Laboratory for International Security Studies","PRIMUS, Charles University, team member"),
          ("2022 – 2024","Behavioral organizational politics: Experiments in prosocial political behavior","Czech Science Foundation, team member"),
          ("2022 – 2023","Cheating and victims’ characteristics","Internal Grant Agency, Prague University of Economics and Business, PI"),
          ("2021 – 2023","Norm-nudging: Theoretical framework and implementation guidelines","Internal Grant Agency, Prague University of Economics and Business, PI"),
          ("2019 – 2022","Experimental study of predictors of corrupt behavior","Czech Science Foundation, team member"),
          ("2018 – 2021","Testing external validity of experiments on dishonest behavior","Czech Science Foundation, team member"),
          ("2016 – 2018","Modernization and internationalization of the teaching of statistical analysis","Charles University, PI")]
AWARDS = [("2026","[SIPS Commendation](https://improvingpsych.org/2026/07/21/sips-2026-awards-announced/)","Society for the Improvement of Psychological Science; for [Knöchel et al. (2025)](#paper/10.1007/s43681-025-00768-8), as one of 20 co-authors"),
          ("2025","[Robert B. Cialdini Prize](https://spsp.org/membership/awards/outstanding-contributions/cialdini-prize)","Society for Personality and Social Psychology; for [Vlasceanu et al. (2024)](#paper/10.1126/sciadv.adj5778), as one of 256 co-authors"),
          ("2022","Dean’s Award for Best Publication, 1st place","Faculty of Business Administration, Prague University of Economics and Business"),
          ("2021","Dean’s Award for Best Publication, 1st place","Faculty of Business Administration, Prague University of Economics and Business"),
          ("2021","Rector’s Award, 2nd place","Prague University of Economics and Business"),
          ("2017","Rector’s Award, 3rd place","Prague University of Economics and Business"),
          ("2013","ESOP Prize for Excellent Student Research Work","Faculty of Business Administration, Prague University of Economics and Business")]
SERVICE = [("2022 –","Reviewer, Grant Agency of Charles University"),
           ("2019 –","Reviewer, Technology Agency of the Czech Republic"),
           ("2016 –","Member, Ethics Committee of the Environment Center, Charles University"),
           ("2013 –","Journal reviewer: Royal Society Open Science, International Studies Quarterly, Experimental Economics, Behavior Research Methods, Journal of Behavioral Decision Making and others"),
           ("2023 – 2024","Member, Ethics Committee for Research, Faculty of Social Sciences"),
           ("2022 – 2024","Member, Beyond Nuclear Deterrence Working Group, Harvard [Belfer Center](https://www.belfercenter.org/)"),
           ("2020","Chair, Methodology Working Group, [32nd International Congress of Psychology](https://www.icp2020.com/)")]
MEMBER = [("2026 –","International Society for Moral Psychology"),("2025 –","[Society for the Improvement of Psychological Science](https://improvingpsych.org/)"),
          ("2017 –","[Psychological Science Accelerator](https://psysciacc.org/)"),("2016 –","[Society for Judgment and Decision Making](https://sjdm.org/)")]

# Headline numbers, computed from publications.json (OpenAlex) at every build,
# so they follow the monthly refresh (Marek, 2026-11-28; before: set by hand from WoS and Scholar).
_cites = sorted((p.get("c") or 0 for p in PUBS), reverse=True)
STATS = dict(pubs=len(PUBS),
             cites="{:,}".format(sum(_cites)),
             h=sum(1 for i, c in enumerate(_cites, 1) if c >= i))
SELECTED_DOIS = ["10.1038/s41586-023-06840-9","10.1073/pnas.2111091119","10.1038/s41562-024-02009-0",
                 "10.1016/j.joep.2024.102772","10.1177/13540661251353107","10.1027/1864-9335/a000178"]

# Icon shapes, 24 x 24. The logos are from Simple Icons (public domain); mail and cv were drawn for this page.
# university = the crown of Charles University (its logo since 2023); lab = the PLESS circle: five rings of 4, 8, 16, 32 and 64 sectors.
ICONS = {
    "mail": "M1.5 4h21A1.5 1.5 0 0 1 24 5.5v.6l-12 7.2L0 6.1v-.6A1.5 1.5 0 0 1 1.5 4zM0 8.3l12 7.2 12-7.2v10.2a1.5 1.5 0 0 1-1.5 1.5h-21A1.5 1.5 0 0 1 0 18.5z",
    "scholar": "M5.242 13.769L0 9.5 12 0l12 9.5-5.242 4.269C17.548 11.249 14.978 9.5 12 9.5c-2.977 0-5.548 1.748-6.758 4.269zM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14z",
    "orcid": "M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 4.022-2.484 4.022-3.722 0-2.016-1.284-3.722-4.097-3.722h-2.222z",
    "osf": "M12.088 0a2.984 2.984 0 0 0-2.986 2.984 2.984 2.984 0 0 0 .525 1.68 2.654 2.654 0 0 1 2.482-1.734c1.121 0 2.083.706 2.467 1.695a2.984 2.984 0 0 0 .496-1.64A2.984 2.984 0 0 0 12.088 0zM5.65 2.666A2.984 2.984 0 0 0 2.666 5.65 2.984 2.984 0 0 0 5.65 8.635 2.984 2.984 0 0 0 8.635 5.65 2.984 2.984 0 0 0 5.65 2.666zm12.7 0a2.984 2.984 0 0 0-2.985 2.984 2.984 2.984 0 0 0 2.985 2.985 2.984 2.984 0 0 0 2.986-2.985 2.984 2.984 0 0 0-2.986-2.984zm-6.24.764a2.147 2.147 0 0 0-2.147 2.146 2.147 2.147 0 0 0 2.146 2.147 2.147 2.147 0 0 0 2.147-2.147 2.147 2.147 0 0 0-2.147-2.146zM9.112 6.04a3.497 3.497 0 0 1-2.984 3.06 2.147 2.147 0 0 0 1.363.493A2.147 2.147 0 0 0 9.64 7.447a2.147 2.147 0 0 0-.526-1.406zm5.782.047a2.147 2.147 0 0 0-.489 1.36 2.147 2.147 0 0 0 2.147 2.146 2.147 2.147 0 0 0 1.355-.489 3.494 3.494 0 0 1-3.013-3.017zM2.985 9.016A2.984 2.984 0 0 0 0 12a2.984 2.984 0 0 0 2.984 2.984 2.984 2.984 0 0 0 1.659-.505A2.655 2.655 0 0 1 2.922 12c0-1.131.719-2.102 1.723-2.479a2.984 2.984 0 0 0-1.66-.505zm18.03 0a2.984 2.984 0 0 0-1.673.52 2.655 2.655 0 0 1 1.71 2.474c0 1.12-.705 2.082-1.695 2.467a2.984 2.984 0 0 0 1.659.507A2.984 2.984 0 0 0 24 12a2.984 2.984 0 0 0-2.984-2.984zm-15.447.838A2.147 2.147 0 0 0 3.422 12a2.147 2.147 0 0 0 2.146 2.146A2.147 2.147 0 0 0 7.715 12a2.147 2.147 0 0 0-2.147-2.146zm12.838.01a2.147 2.147 0 0 0-2.146 2.146 2.147 2.147 0 0 0 2.146 2.146 2.147 2.147 0 0 0 2.147-2.146 2.147 2.147 0 0 0-2.147-2.147zM7.492 14.376a2.147 2.147 0 0 0-1.398.518 3.496 3.496 0 0 1 3.015 3.037 2.147 2.147 0 0 0 .53-1.409 2.147 2.147 0 0 0-2.147-2.146zm9.06 0a2.147 2.147 0 0 0-2.146 2.146 2.147 2.147 0 0 0 .492 1.362 3.495 3.495 0 0 1 3.047-2.996 2.147 2.147 0 0 0-1.392-.512zm-10.902.988a2.984 2.984 0 0 0-2.984 2.985 2.984 2.984 0 0 0 2.984 2.986 2.984 2.984 0 0 0 2.985-2.986 2.984 2.984 0 0 0-2.985-2.985zm12.7 0a2.984 2.984 0 0 0-2.985 2.985 2.984 2.984 0 0 0 2.985 2.986 2.984 2.984 0 0 0 2.986-2.986 2.984 2.984 0 0 0-2.986-2.985zm-6.35.908a2.147 2.147 0 0 0-2.146 2.147A2.147 2.147 0 0 0 12 20.566a2.147 2.147 0 0 0 2.146-2.146A2.147 2.147 0 0 0 12 16.273zm2.268 3.504A2.65 2.65 0 0 1 12 21.067a2.65 2.65 0 0 1-2.188-1.16 2.734 2.635 0 0 0-.46 1.458A2.734 2.635 0 0 0 12.086 24a2.734 2.635 0 0 0 2.734-2.635 2.734 2.635 0 0 0-.552-1.588z",
    "cv": "M4 0h10.5L20 5.5V24H4zM13.5 1.8v4.7h4.7zM7 10v1.7h10V10zM7 13.6v1.7h10v-1.7zM7 17.2v1.7h7v-1.7z",
    "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
    "twitter": "M21.543 7.104c.015.211.015.423.015.636 0 6.507-4.954 14.01-14.01 14.01v-.003A13.94 13.94 0 0 1 0 19.539a9.88 9.88 0 0 0 7.287-2.041 4.93 4.93 0 0 1-4.6-3.42 4.916 4.916 0 0 0 2.223-.084A4.926 4.926 0 0 1 .96 9.167v-.062a4.887 4.887 0 0 0 2.235.616A4.928 4.928 0 0 1 1.67 3.148 13.98 13.98 0 0 0 11.82 8.292a4.929 4.929 0 0 1 8.39-4.49 9.868 9.868 0 0 0 3.128-1.196 4.941 4.941 0 0 1-2.165 2.724A9.828 9.828 0 0 0 24 4.555a10.019 10.019 0 0 1-2.457 2.549z",
    "bluesky": "M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.995C2.566.944 1.561 1.266.902 1.565.139 1.908 0 3.08 0 3.768c0 .69.378 5.65.624 6.479.815 2.736 3.713 3.66 6.383 3.364.136-.02.275-.039.415-.056-.138.022-.276.04-.415.056-3.912.58-7.387 2.005-2.83 7.078 5.013 5.19 6.87-1.113 7.823-4.308.953 3.195 2.05 9.271 7.733 4.308 4.267-4.308 1.172-6.498-2.74-7.078a8.741 8.741 0 0 1-.415-.056c.14.017.279.036.415.056 2.67.297 5.568-.628 6.383-3.364.246-.828.624-5.79.624-6.478 0-.69-.139-1.861-.902-2.206-.659-.298-1.664-.62-4.3 1.24C16.046 4.748 13.087 8.687 12 10.8Z",
    "university": "M23.191 11.394c-0.225 -0.126 -0.468 -0.19 -0.71 -0.199c0.343 -0.896 0.353 -1.858 0.07 -2.729c-0.891 0.213 -1.707 0.722 -2.293 1.482c-0.134 -0.201 -0.315 -0.375 -0.54 -0.502c-0.766 -0.43 -1.738 -0.152 -2.172 0.619c-0.433 0.772 -0.163 1.746 0.603 2.176c0.396 0.222 0.846 0.253 1.25 0.127c-0.708 0.763 -1.716 1.242 -2.838 1.242c-1.764 -0 -3.246 -1.181 -3.715 -2.793c0.289 0.304 0.695 0.494 1.145 0.494c0.879 -0 1.59 -0.718 1.59 -1.603c0 -0.885 -0.712 -1.603 -1.59 -1.603c-0.258 -0 -0.501 0.063 -0.717 0.173c-0.14 -0.949 -0.601 -1.793 -1.274 -2.414c-0.673 0.622 -1.135 1.465 -1.274 2.414c-0.216 -0.11 -0.458 -0.173 -0.717 -0.173c-0.878 -0 -1.59 0.717 -1.59 1.603c0 0.885 0.712 1.603 1.59 1.603c0.451 -0 0.856 -0.19 1.146 -0.494c-0.469 1.612 -1.951 2.793 -3.715 2.793c-1.123 -0 -2.131 -0.479 -2.838 -1.242c0.403 0.126 0.854 0.095 1.25 -0.127c0.766 -0.43 1.035 -1.404 0.603 -2.176c-0.433 -0.772 -1.405 -1.049 -2.172 -0.619c-0.225 0.126 -0.406 0.301 -0.54 0.502c-0.586 -0.759 -1.402 -1.269 -2.293 -1.482c-0.283 0.871 -0.272 1.833 0.07 2.729c-0.242 0.01 -0.485 0.073 -0.71 0.199c-0.766 0.43 -1.035 1.404 -0.603 2.176c0.433 0.772 1.405 1.049 2.171 0.619c0.28 -0.157 0.491 -0.388 0.628 -0.653c0.442 0.837 0.693 1.79 0.693 2.803c0 0.374 -0.034 0.74 -0.1 1.095c-0.012 0.067 0.03 0.129 0.097 0.139c2.384 0.355 5.237 0.561 8.304 0.561s5.92 -0.206 8.304 -0.561c0.067 -0.01 0.109 -0.073 0.097 -0.139c-0.065 -0.355 -0.099 -0.721 -0.099 -1.095c0 -1.012 0.251 -1.966 0.693 -2.803c0.137 0.266 0.348 0.496 0.627 0.653c0.766 0.43 1.738 0.152 2.171 -0.619c0.433 -0.772 0.164 -1.746 -0.603 -2.176",
    "lab": "M12 12L14 10.67A2.4 2.4 0 0 1 13.33 14zM12 12L10 13.33A2.4 2.4 0 0 1 10.67 10zM14 10.67L15.99 9.33A4.8 4.8 0 0 1 16.71 12.94L14.35 12.47A2.4 2.4 0 0 0 14 10.67zM13.33 14L14.67 15.99A4.8 4.8 0 0 1 11.06 16.71L11.53 14.35A2.4 2.4 0 0 0 13.33 14zM10 13.33L8.01 14.67A4.8 4.8 0 0 1 7.29 11.06L9.65 11.53A2.4 2.4 0 0 0 10 13.33zM10.67 10L9.33 8.01A4.8 4.8 0 0 1 12.94 7.29L12.47 9.65A2.4 2.4 0 0 0 10.67 10zM16.71 11.06L19.06 10.6A7.2 7.2 0 0 1 19.06 13.4L16.71 12.94A4.8 4.8 0 0 0 16.71 11.06zM15.99 14.67L17.99 16A7.2 7.2 0 0 1 16 17.99L14.67 15.99A4.8 4.8 0 0 0 15.99 14.67zM12.94 16.71L13.4 19.06A7.2 7.2 0 0 1 10.6 19.06L11.06 16.71A4.8 4.8 0 0 0 12.94 16.71zM9.33 15.99L8 17.99A7.2 7.2 0 0 1 6.01 16L8.01 14.67A4.8 4.8 0 0 0 9.33 15.99zM7.29 12.94L4.94 13.4A7.2 7.2 0 0 1 4.94 10.6L7.29 11.06A4.8 4.8 0 0 0 7.29 12.94zM8.01 9.33L6.01 8A7.2 7.2 0 0 1 8 6.01L9.33 8.01A4.8 4.8 0 0 0 8.01 9.33zM11.06 7.29L10.6 4.94A7.2 7.2 0 0 1 13.4 4.94L12.94 7.29A4.8 4.8 0 0 0 11.06 7.29zM14.67 8.01L16 6.01A7.2 7.2 0 0 1 17.99 8L15.99 9.33A4.8 4.8 0 0 0 14.67 8.01zM18.65 9.24L20.87 8.33A9.6 9.6 0 0 1 21.42 10.13L19.06 10.6A7.2 7.2 0 0 0 18.65 9.24zM19.2 12L21.6 12A9.6 9.6 0 0 1 21.42 13.87L19.06 13.4A7.2 7.2 0 0 0 19.2 12zM18.65 14.76L20.87 15.67A9.6 9.6 0 0 1 19.98 17.33L17.99 16A7.2 7.2 0 0 0 18.65 14.76zM17.09 17.09L18.79 18.79A9.6 9.6 0 0 1 17.33 19.98L16 17.99A7.2 7.2 0 0 0 17.09 17.09zM14.76 18.65L15.67 20.87A9.6 9.6 0 0 1 13.87 21.42L13.4 19.06A7.2 7.2 0 0 0 14.76 18.65zM12 19.2L12 21.6A9.6 9.6 0 0 1 10.13 21.42L10.6 19.06A7.2 7.2 0 0 0 12 19.2zM9.24 18.65L8.33 20.87A9.6 9.6 0 0 1 6.67 19.98L8 17.99A7.2 7.2 0 0 0 9.24 18.65zM6.91 17.09L5.21 18.79A9.6 9.6 0 0 1 4.02 17.33L6.01 16A7.2 7.2 0 0 0 6.91 17.09zM5.35 14.76L3.13 15.67A9.6 9.6 0 0 1 2.58 13.87L4.94 13.4A7.2 7.2 0 0 0 5.35 14.76zM4.8 12L2.4 12A9.6 9.6 0 0 1 2.58 10.13L4.94 10.6A7.2 7.2 0 0 0 4.8 12zM5.35 9.24L3.13 8.33A9.6 9.6 0 0 1 4.02 6.67L6.01 8A7.2 7.2 0 0 0 5.35 9.24zM6.91 6.91L5.21 5.21A9.6 9.6 0 0 1 6.67 4.02L8 6.01A7.2 7.2 0 0 0 6.91 6.91zM9.24 5.35L8.33 3.13A9.6 9.6 0 0 1 10.13 2.58L10.6 4.94A7.2 7.2 0 0 0 9.24 5.35zM12 4.8L12 2.4A9.6 9.6 0 0 1 13.87 2.58L13.4 4.94A7.2 7.2 0 0 0 12 4.8zM14.76 5.35L15.67 3.13A9.6 9.6 0 0 1 17.33 4.02L16 6.01A7.2 7.2 0 0 0 14.76 5.35zM17.09 6.91L18.79 5.21A9.6 9.6 0 0 1 19.98 6.67L17.99 8A7.2 7.2 0 0 0 17.09 6.91zM20.47 7.47L22.58 6.34A12 12 0 0 1 23.09 7.41L20.87 8.33A9.6 9.6 0 0 0 20.47 7.47zM21.19 9.21L23.48 8.52A12 12 0 0 1 23.77 9.66L21.42 10.13A9.6 9.6 0 0 0 21.19 9.21zM21.55 11.06L23.94 10.82A12 12 0 0 1 24 12L21.6 12A9.6 9.6 0 0 0 21.55 11.06zM21.55 12.94L23.94 13.18A12 12 0 0 1 23.77 14.34L21.42 13.87A9.6 9.6 0 0 0 21.55 12.94zM21.19 14.79L23.48 15.48A12 12 0 0 1 23.09 16.59L20.87 15.67A9.6 9.6 0 0 0 21.19 14.79zM20.47 16.53L22.58 17.66A12 12 0 0 1 21.98 18.67L19.98 17.33A9.6 9.6 0 0 0 20.47 16.53zM19.42 18.09L21.28 19.61A12 12 0 0 1 20.49 20.49L18.79 18.79A9.6 9.6 0 0 0 19.42 18.09zM18.09 19.42L19.61 21.28A12 12 0 0 1 18.67 21.98L17.33 19.98A9.6 9.6 0 0 0 18.09 19.42zM16.53 20.47L17.66 22.58A12 12 0 0 1 16.59 23.09L15.67 20.87A9.6 9.6 0 0 0 16.53 20.47zM14.79 21.19L15.48 23.48A12 12 0 0 1 14.34 23.77L13.87 21.42A9.6 9.6 0 0 0 14.79 21.19zM12.94 21.55L13.18 23.94A12 12 0 0 1 12 24L12 21.6A9.6 9.6 0 0 0 12.94 21.55zM11.06 21.55L10.82 23.94A12 12 0 0 1 9.66 23.77L10.13 21.42A9.6 9.6 0 0 0 11.06 21.55zM9.21 21.19L8.52 23.48A12 12 0 0 1 7.41 23.09L8.33 20.87A9.6 9.6 0 0 0 9.21 21.19zM7.47 20.47L6.34 22.58A12 12 0 0 1 5.33 21.98L6.67 19.98A9.6 9.6 0 0 0 7.47 20.47zM5.91 19.42L4.39 21.28A12 12 0 0 1 3.51 20.49L5.21 18.79A9.6 9.6 0 0 0 5.91 19.42zM4.58 18.09L2.72 19.61A12 12 0 0 1 2.02 18.67L4.02 17.33A9.6 9.6 0 0 0 4.58 18.09zM3.53 16.53L1.42 17.66A12 12 0 0 1 0.91 16.59L3.13 15.67A9.6 9.6 0 0 0 3.53 16.53zM2.81 14.79L0.52 15.48A12 12 0 0 1 0.23 14.34L2.58 13.87A9.6 9.6 0 0 0 2.81 14.79zM2.45 12.94L0.06 13.18A12 12 0 0 1 0 12L2.4 12A9.6 9.6 0 0 0 2.45 12.94zM2.45 11.06L0.06 10.82A12 12 0 0 1 0.23 9.66L2.58 10.13A9.6 9.6 0 0 0 2.45 11.06zM2.81 9.21L0.52 8.52A12 12 0 0 1 0.91 7.41L3.13 8.33A9.6 9.6 0 0 0 2.81 9.21zM3.53 7.47L1.42 6.34A12 12 0 0 1 2.02 5.33L4.02 6.67A9.6 9.6 0 0 0 3.53 7.47zM4.58 5.91L2.72 4.39A12 12 0 0 1 3.51 3.51L5.21 5.21A9.6 9.6 0 0 0 4.58 5.91zM5.91 4.58L4.39 2.72A12 12 0 0 1 5.33 2.02L6.67 4.02A9.6 9.6 0 0 0 5.91 4.58zM7.47 3.53L6.34 1.42A12 12 0 0 1 7.41 0.91L8.33 3.13A9.6 9.6 0 0 0 7.47 3.53zM9.21 2.81L8.52 0.52A12 12 0 0 1 9.66 0.23L10.13 2.58A9.6 9.6 0 0 0 9.21 2.81zM11.06 2.45L10.82 0.06A12 12 0 0 1 12 0L12 2.4A9.6 9.6 0 0 0 11.06 2.45zM12.94 2.45L13.18 0.06A12 12 0 0 1 14.34 0.23L13.87 2.58A9.6 9.6 0 0 0 12.94 2.45zM14.79 2.81L15.48 0.52A12 12 0 0 1 16.59 0.91L15.67 3.13A9.6 9.6 0 0 0 14.79 2.81zM16.53 3.53L17.66 1.42A12 12 0 0 1 18.67 2.02L17.33 4.02A9.6 9.6 0 0 0 16.53 3.53zM18.09 4.58L19.61 2.72A12 12 0 0 1 20.49 3.51L18.79 5.21A9.6 9.6 0 0 0 18.09 4.58zM19.42 5.91L21.28 4.39A12 12 0 0 1 21.98 5.33L19.98 6.67A9.6 9.6 0 0 0 19.42 5.91z",
}

# Marek's own addresses (27 Dec 2026). It is always called Twitter, never X.
# (icon, name shown when the mouse is over it, address); the e-mail icon is in template.html.
LINKS = [("scholar","Google Scholar","https://scholar.google.com/citations?user=Lkzc2YYAAAAJ"),
         ("orcid","ORCID","https://orcid.org/0000-0003-3413-9062"),
         ("osf","OSF","https://osf.io/mk9cg/"),
         ("cv","CV (PDF)","CV_Vranka.pdf"),
         ("linkedin","LinkedIn","https://www.linkedin.com/in/marek-vranka-1810079b/"),
         ("twitter","Twitter","https://x.com/mVranka"),
         ("bluesky","Bluesky","https://bsky.app/profile/mvranka.bsky.social"),
         ("university","Charles University","https://fsv.cuni.cz/contacts/people/32329117"),
         ("lab","PLESS laboratory","https://www.pless.cz/")]

for i, p in enumerate(PUBS):
    p["id"] = i
    p.setdefault("co", [])
    p.setdefault("c", None)
    p.setdefault("pdf", "")

# ---------------------------------------------------------------- fragments
def esc(s): return html.escape(s, quote=False)

def paras(t):
    """Blank line = new paragraph; a paragraph starting with ## is a heading."""
    out = []
    for x in t.split("\n\n"):
        x = md(x.strip().replace("\n", " "))
        out.append("<h2>%s</h2>" % x[3:] if x.startswith("## ") else "<p>%s</p>" % x)
    return "".join(out)

def rows(items):
    """(when, text) or (when, text, second line)"""
    return "".join('<div class="row"><div class="when">%s</div><div>%s%s</div></div>'
                   % (r[0], md(r[1]), '<div class="sub">%s</div>' % md(r[2]) if len(r) > 2 else "") for r in items)

by_doi = {(p.get("doi") or "").lower(): p for p in PUBS}
sel = sorted((by_doi[d.lower()] for d in SELECTED_DOIS if d.lower() in by_doi), key=lambda p: -p["y"])
sel_html = "".join('<li><a href="#paper/%s">%s</a><br><em>%s</em>, %s</li>'
                   % (p["doi"].lower(), esc(p["t2"]), esc(p["j"]), p["y"]) for p in sel)

japan_topics_html = re.sub(r"^- +\*\*(.+?)\*\*: *(.+)$", r'<li>\1<br><span style="color:var(--gray)">\2</span></li>',
                           md(TEXTS["Japan: talks I can give"]), flags=re.M)

def icon(name):
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="%s"/></svg>' % ICONS[name]

links_html = "".join('<li>%s</li>' % link(u, icon(i)).replace("<a ", '<a title="%s" aria-label="%s" ' % (n, n), 1) for i, n, u in LINKS)

CSS = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
JS = open(os.path.join(ROOT, "app.js"), encoding="utf-8").read()

TPL = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()

out = (TPL
    .replace("__CSS__", CSS)
    .replace("__JS__", JS)
    .replace("__NAME__", NAME)
    .replace("__ROLE__", ROLE)
    .replace("__INST__", INST)
    .replace("__BIO__", paras(TEXTS["Home: introduction"]))
    .replace("__JAPAN_BANNER__", paras(TEXTS["Home: box about Japan"]))
    .replace("__JAPAN_EN__", paras(TEXTS["Japan: main text"]))
    .replace("__JAPAN_TOPICS__", japan_topics_html)
    .replace("__NEWS__", rows(NEWS[:NEWS_SHOWN]))
    .replace("__NEWS_OLD__", rows(NEWS[NEWS_SHOWN:]))
    .replace("__TALKS__", rows(listed("talk")))
    .replace("__MEDIA__", rows(listed("media")))
    .replace("__EVENTS__", rows(listed("event")))
    .replace("__GRANTS__", rows(GRANTS))
    .replace("__AWARDS__", rows(AWARDS))
    .replace("__SELPUBS__", sel_html)
    .replace("__EDU__", rows(EDU))
    .replace("__POS__", rows(POS))
    .replace("__TEACH__", paras(TEXTS["Vita: teaching"]))
    .replace("__SERVICE__", rows(SERVICE))
    .replace("__MEMBER__", rows(MEMBER))
    .replace("__MAIL_ICON__", icon("mail"))
    .replace("__LINKS__", links_html)
    .replace("__NPUBS__", str(STATS["pubs"]))
    .replace("__NCITES__", STATS["cites"])
    .replace("__HINDEX__", str(STATS["h"]))
    .replace("__UPDATED__", UPDATED)
    .replace("__YEAR__", str(date.today().year))
    .replace("__PUBS_JSON__", json.dumps(PUBS, ensure_ascii=False))
    .replace("__TOPICS_JSON__", json.dumps(TOPICS, ensure_ascii=False))
    .replace("__METHODS_JSON__", json.dumps(METHODS, ensure_ascii=False))
    .replace("__COLORS_JSON__", json.dumps(STRAND_COLORS, ensure_ascii=False))
)

open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("Built index.html: %d KB, %d publications, %d with citations"
      % (len(out) / 1024, len(PUBS), sum(1 for p in PUBS if p.get("c") is not None)))
