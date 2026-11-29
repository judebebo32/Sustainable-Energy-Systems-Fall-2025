import os, sys, json
OUT = sys.argv[1]
PROFILE = "https://www.judeokolie.com"
YT = "https://www.youtube.com/watch?v="
A = ".gitbook/assets"
TXT = "Kreith, *Principles of Sustainable Energy Systems*, 2nd ed."

L_SDG7 = "[UN Sustainable Development Goal 7: Affordable and clean energy](https://sdgs.un.org/goals/goal7)"
L_LIT = "[Energy Literacy: Essential Principles and Fundamental Concepts (U.S. DOE)](https://www.energy.gov/eere/education/energy-literacy-essential-principles-energy-education)"
L_UNC = "[Unconventional Fossil Fuels Factsheet (University of Michigan CSS)](https://css.umich.edu/publications/factsheets/energy/unconventional-fossil-fuels-factsheet)"
L_CVU = "[Conventional vs. unconventional resources (Energy Education)](https://www.energyeducation.ca/encyclopedia/Conventional_vs_unconventional_resource)"
L_XOM = "[ExxonMobil Global Outlook](https://corporate.exxonmobil.com/sustainability-and-reports/global-outlook)"
L_IND = "[Industrial energy use (Diversegy)](https://diversegy.com/industrial-energy-use/)"
L_OLCA = "[Download openLCA (GreenDelta)](https://www.openlca.org/download/)"

# Weeks follow the syllabus schedule table. files: (src, label, kind)
WEEKS = [
 dict(n=1, mod=1, slug="week-01-sustainability-challenges", title="Sustainability Challenges and Wicked Problems",
      read=[L_SDG7, "Systems thinking and wicked problems (class handout)", f"{TXT} Chapter 1, pp. 1–6"],
      topics=["Wicked problems", "*Before the Flood* documentary (Friday)", "Sustainable energy systems: definitions, indicators and stakeholders", "Challenges of sustainable engineering"],
      obj=["Explain what makes a problem 'wicked' and why sustainability and climate change fit that description.",
           "Define a sustainable energy system and name indicators used to judge one.",
           "Identify the stakeholders in an energy decision and how their interests conflict.",
           "Connect the course to UN Sustainable Development Goal 7."],
      files=[("wk01_wicked.pdf", "Wicked Problems Manual", "Handout"),
             ("wk01_activity.pdf", "Classroom activity: Foundations of sustainable energy systems", "Activity")],
      videos=[("Ldza3txPNTA", "Wicked Problems (Systems Innovation)"),
              ("D9xFFyUOpXo", "Before the Flood: official trailer (National Geographic)"),
              ("HyjNKnjpRvU", "SDG 7: Affordable and Clean Energy (UNSW)")],
      note="The full *Before the Flood* film is screened in class. National Geographic's trailer is above; the film is available on National Geographic's streaming channels."),
 dict(n=2, mod=1, slug="week-02-energy-fundamentals", title="Energy Fundamentals",
      read=[L_LIT, f"{TXT} Chapter 1, pp. 19–21"],
      topics=["Quiz 1", "Introduction to energy literacy", "Overview of different energy sources", "Future energy scenario for the United States", "Team activity on sustainable energy systems"],
      obj=["Use energy units and conversions and apply the first and second laws of thermodynamics to energy systems.",
           "Describe the main primary energy sources and how each is converted to useful energy.",
           "Apply systems thinking to an energy system and trace how failures cascade.",
           "Discuss plausible future energy scenarios for the United States."],
      files=[("wk02_lecture.pdf", "Lecture: Introduction to sustainable energy systems", "Lecture"),
             ("wk02_systems.pdf", "Systems thinking case studies (team activity)", "Activity"),
             ("quiz1_noans.pdf", "Quiz 1: Before the Flood and energy literacy", "Quiz")],
      videos=[("mvOTaytRPmE", "Energy Literacy Essential Principle #1 (U.S. DOE)"),
              ("4lrKZDaIFo0", "Energy Literacy Essential Principle #2 (U.S. DOE)"),
              ("InDvrG-8qOc", "Systems Thinking Explained (IDEO U)")]),
 dict(n=3, mod=2, slug="week-03-04-economics-of-energy", title="Economics of Energy Generation", weeks="3–4",
      read=[f"{TXT} Chapter 2, pp. 81–128"],
      topics=["Quizzes 2 and 3", "Unit cost of energy, time value of money, payback period", "Societal and environmental cost, levelized cost of energy (LCOE)",
              "Input–output analysis and energy system analysis methodology", "Energy return on energy invested (EROI)", "Sensitivity and uncertainty analysis"],
      obj=["Apply the time value of money (present worth, annuities, discount rate) to energy projects.",
           "Calculate depreciation by straight-line, declining-balance and MACRS methods.",
           "Compute simple and discounted payback, net present value and total life-cycle cost.",
           "Calculate and compare the levelized cost of energy for different technologies.",
           "Calculate EROI and net energy and explain why they matter for energy transitions.",
           "Run a sensitivity analysis on the key inputs of an energy project."],
      files=[("wk03_workbook.pdf", "Workbook: Energy economics, Part A", "Workbook"),
             ("wk03_depreciation.pdf", "Depreciation methods and Excel formulas", "Handout"),
             ("wk04_workbook.pdf", "Workbook: Energy return on investment and energy accounting", "Workbook"),
             ("quiz2_noans.pdf", "Quiz 2: Energy economics", "Quiz")],
      videos=[("cy4PiY5ERTI", "Time Value of Money: present value vs future value"),
              ("N-lN5xORIwc", "Net Present Value (NPV) explained"),
              ("UjJKJp_CHgI", "What is LCOE (Levelized Cost of Energy)?"),
              ("i-891blV02c", "Does LCOE give us the right numbers? (Just Have a Think)"),
              ("2AwIgeyPtJY", "EROI: Energy Return on Energy Investment explained")]),
 dict(n=5, mod=0, slug="week-05-individual-project-1", title="Individual Project 1: Economics of Energy Generation",
      read=["Report and presentation due Friday"],
      topics=["Each student is assigned a project on the economics of energy generation", "Report and presentation on Friday"],
      obj=["Apply LCOE, NPV, payback and sensitivity analysis to a real technology choice.",
           "Justify a recommendation with economic, environmental and practical arguments.",
           "Present the analysis clearly in a short report and talk."],
      files=[("indiv_project.pdf", "Individual Project 1: Energy storage and generation economics", "Project brief")],
      videos=[]),
 dict(n=6, mod=3, slug="week-06-energy-supply-fossils", title="Energy Supply (Fossils) and Demand",
      read=[f"{TXT} Chapter 1, pp. 6–16", L_IND, L_XOM, L_CVU, L_UNC],
      topics=["Quiz 4", "Energy demand and exponential growth", "Conventional fossil resources: oil, natural gas, coal",
              "Unconventional resources: oil sands, oil shale, shale gas, coal-bed methane"],
      obj=["Describe energy demand by sector (industrial, residential, transport) and model exponential growth.",
           "Explain how oil, natural gas and coal form and how they are used.",
           "Distinguish conventional from unconventional resources and explain hydraulic fracturing.",
           "Evaluate fossil and renewable options using economic and ethical criteria."],
      files=[("wk06_conv_unconv.pdf", "Lecture: Conventional and unconventional energy sources", "Lecture"),
             ("quiz3_noans.pdf", "Quiz: Conventional and unconventional fossil fuels", "Quiz"),
             ("wk06_case1.pdf", "Case study 1: Marcellus shale gas vs. wind + battery storage", "Case study"),
             ("wk06_case2.pdf", "Case study 2: Gas peaker vs. solar PV + battery", "Case study"),
             ("wk06_case3.pdf", "Case study 3: Enhanced geothermal vs. natural gas with CCS", "Case study"),
             ("proj1_switch_workbook.pdf", "Workbook: *Switch* energy documentary", "Workbook"),
             ("proj1_rubric.pdf", "Grading rubric: *Switch* workbook", "Rubric")],
      videos=[("RpBLkITovrQ", "Unconventional Oil Explained"),
              ("Tudal_4x4F0", "How does fracking work? (TED-Ed)"),
              ("RvaE0PFna84", "Switch: The Complete Film (Switch Energy Alliance)")],
      note="The three case studies are individual assignments on the economic and ethical comparison of energy technologies. Each student works on one case."),
 dict(n=7, mod=3, slug="week-07-site-visits", title="Site Visits and Guest Lectures",
      read=["No assigned reading"], topics=["Site visits and guest lectures"],
      obj=["Relate classroom concepts to an operating energy or industrial facility.",
           "Write a concise technical site-visit report."],
      files=[], videos=[],
      note="Site visits count toward the site-visit report grade (10%). Bring questions on energy use, emissions and economics."),
 dict(n=8, mod=4, slug="week-08-09-renewable-energy", title="Renewable Energy Technologies", weeks="8–9",
      read=[f"{TXT} Chapters 3 and 10 (Week 8)", f"{TXT} Chapters 4 and 5 (Week 9)"],
      topics=["Quizzes 5 and 6", "Introduction to renewable energy technologies", "Wind", "Energy storage", "Solar", "Biomass, including coal"],
      obj=["Estimate wind power from rotor area and wind speed and explain the Betz limit.",
           "Compare small and large turbines and the main cost drivers of wind energy.",
           "Explain how photovoltaic cells convert sunlight to electricity and what limits their efficiency.",
           "Compare grid-scale storage options (batteries, pumped hydro, gravity) by cost and role.",
           "Describe biomass conversion routes and assess biomass as a low-carbon fuel."],
      files=[("wk08_renewables.pdf", "Lecture: Renewable energy technologies (wind and solar)", "Lecture"),
             ("quiz4_noans.pdf", "Quiz: Wind and biomass energy", "Quiz")],
      videos=[("xy9nj94xvKA", "How do wind turbines work? (TED-Ed)"),
              ("DILJJwsFl3w", "How does a wind turbine work? (ACCIONA)"),
              ("UVAXkzCVd2s", "Grid-scale battery storage explained"),
              ("fB39BISNt0s", "How to use gravity to store energy (DW Planet A)"),
              ("xKxrkht7CpY", "How do solar panels work? (TED-Ed)"),
              ("yHWcddUZ35s", "Biomass 101 (Student Energy)")]),
 dict(n=10, mod=5, slug="week-10-lca-and-decarbonization", title="Decarbonization and Life Cycle Assessment with openLCA",
      read=[L_OLCA, "Download the ecoinvent (or a free) database for openLCA"],
      topics=["What is decarbonization and the role of LCA", "ISO 14001:2015 framework and benefits", "Goal and scope of life cycle assessment", "Circular economy",
              "Sankey diagrams for mass and energy flows", "Sensitivity analysis", "Ethics in practice"],
      obj=["Explain decarbonization, carbon budgets and Scope 1, 2 and 3 emissions.",
           "Carry out the four ISO 14040 phases of an LCA: goal and scope, inventory, impact assessment, interpretation.",
           "Choose a functional unit and system boundary (cradle-to-gate, cradle-to-grave).",
           "Build a simple product system in openLCA and compare scenarios.",
           "Explain the ISO 14001 environmental management system and circular-economy principles.",
           "Draw and read Sankey diagrams of mass and energy flows.",
           "Apply an ethical decision framework to energy choices."],
      files=[("wk10_decarb.pdf", "Lecture: Introduction to decarbonization", "Lecture"),
             ("wk10_lca.pdf", "Lecture: Introduction to life cycle assessment", "Lecture"),
             ("wk10_openlca_example.pdf", "openLCA worked example: biogas vs. wood-chip CHP", "Tutorial"),
             ("wk10_ethics.pdf", "Lecture: Ethics in practice", "Lecture"),
             ("wk10_ethics_case.pdf", "Ethics case studies (10-step framework)", "Case study")],
      videos=[("PR3ZQKm30-4", "What is decarbonization?"),
              ("SMnioyRxWNk", "What is life cycle assessment? (ecoinvent)"),
              ("2s8wqa_lvoQ", "Life cycle assessment for beginners (Ecochain)"),
              ("FqVMbwhAEW4", "How to import a database and impact methods into openLCA"),
              ("0GO2XV18m-4", "Building a basic model in openLCA"),
              ("jERk13d_v74", "ISO 14001 environmental management systems (ISO)"),
              ("zCRKvDyyHmI", "Explaining the circular economy (Ellen MacArthur Foundation)"),
              ("G6dlvECRfcI", "How to read an energy flow (Sankey) chart (LLNL)"),
              ("ft4UDdpT4v8", "A framework for ethical decision making (Markkula Center)")]),
 dict(n=11, mod=5, slug="week-11-individual-lca-project", title="Individual LCA Project",
      read=["Individual presentation"], topics=["Individual LCA project", "Individual presentation"],
      obj=["Perform a cradle-to-wheel LCA in openLCA with a clear functional unit and boundary.",
           "Interpret and communicate LCA results, including sensitivity to key assumptions."],
      files=[("proj2_lca.pdf", "Life cycle assessment project: gasoline vs. corn bioethanol", "Project brief")],
      videos=[("DI_Pe3ZEzrY", "How to create processes, flows and product systems in openLCA")]),
 dict(n=12, mod=5, slug="week-12-site-visit", title="Site Visit and Guest Speaker",
      read=["No assigned reading"], topics=["Site visit / guest speaker"],
      obj=["Connect industrial decarbonization concepts to practice.", "Prepare the site-visit report."],
      files=[], videos=[]),
 dict(n=13, mod=6, slug="week-13-14-final-project", title="Final Team Project", weeks="13–14",
      read=["Final project presentation"], topics=["Students are assigned a final team project and work in teams", "Final project presentation"],
      obj=["Integrate economic, environmental (LCA) and ethical analysis of an energy system.",
           "Calculate a minimum selling price or LCOE and compare scenarios for a region of study.",
           "Write a professional report (max. 5 pages) and give a team presentation."],
      files=[("final_instructions.pdf", "Final project: report instructions", "Project brief"),
             ("final_rubric.pdf", "Final project: grading rubric", "Rubric")],
      videos=[]),
]

MODULES = {1: "Introduction and Energy Fundamentals", 2: "Energy Accounting", 0: "Individual Project 1",
           3: "Energy Supply (Fossils) and Demand", 4: "Renewable Energy Technologies", 5: "Industrial Decarbonization", 6: "Final Report and Project"}

def wk(m):
    return f"Week {m.get('weeks', m['n'])}"

def modlabel(m):
    return f"Module {m['mod']}: {MODULES[m['mod']]}" if m["mod"] not in (0, 6) else MODULES[m["mod"]]

import re
def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

plan = []
for m in WEEKS:
    m["out"] = []
    for src, label, kind in m["files"]:
        o = f"{m['slug'].split('-')[0]}-{m['slug'].split('-')[1]}-{slugify(label.replace('*',''))}"[:70].rstrip("-") + ".pdf"
        plan.append(dict(src=src, out=o, title=label.replace("*", ""), kind=kind, module=f"{wk(m)} · {modlabel(m)}"))
        m["out"].append((o, label, kind))
plan.append(dict(src="syllabus.pdf", out="syllabus.pdf", title="Course syllabus", kind="Syllabus", module="Fall 2025"))
os.makedirs(OUT, exist_ok=True)
json.dump(plan, open(os.path.join(OUT, "..", "plan.json"), "w"), indent=1)

def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(text.strip() + "\n")

for m in WEEKS:
    L = [f"# {wk(m)}: {m['title']}\n", f"> **{modlabel(m)}**\n"]
    L.append("## Topics and class activities\n"); L += [f"- {t}" for t in m["topics"]]
    L.append("\n## Reading\n\n*Complete readings by Sunday.*\n"); L += [f"- {r}" for r in m["read"]]
    L.append("\n## Learning objectives\n\nBy the end of this week you should be able to:\n")
    L += [f"{i}. {o}" for i, o in enumerate(m["obj"], 1)]
    if m["out"]:
        L.append("\n## Course materials\n")
        for o, label, kind in m["out"]:
            L.append(f'{{% file src="../{A}/{o}" %}}\n{kind}: {label}\n{{% endfile %}}\n')
    if m.get("note"):
        L.append(f'{{% hint style="info" %}}\n{m["note"]}\n{{% endhint %}}\n')
    if m["videos"]:
        L.append("## Videos\n\n*Public videos selected to support this week's topics.*\n")
        for v, t in m["videos"]:
            L.append(f'{{% embed url="{YT}{v}" %}}\n{t}\n{{% endembed %}}\n')
    w(f"{m['slug']}.md", "\n".join(L))

# projects page
P = ["# Projects and Assessments\n",
     "The course grade is built from individual research projects, weekly quizzes, site-visit reports and a final team project. Briefs and rubrics are below; each also appears on its week's page.\n",
     "| Assessment | When | Weight |", "|---|---|---|",
     "| Class attendance and participation | Every week | 10% |", "| Reading discussion | Weekly | 15% |",
     "| Individual research work (projects and case studies) | Weeks 5, 6 and 11 | 15% |", "| Site-visit reports | Weeks 7 and 12 | 10% |",
     "| Class quizzes | Mondays | 15% |", "| Final team project | Weeks 13–14 | 35% |\n"]
groups = [("Individual research projects", ["Project brief", "Case study", "Workbook", "Rubric"], [5, 6, 11]),
          ("Final team project", ["Project brief", "Rubric"], [13]),
          ("Quizzes", ["Quiz"], None)]
for title, kinds, weeks in groups:
    P.append(f"## {title}\n")
    for m in WEEKS:
        if weeks is not None and m["n"] not in weeks: continue
        for o, label, kind in m["out"]:
            if kind in kinds and not (title == "Individual research projects" and m["n"] == 6 and kind == "Case study" and False):
                if title != "Quizzes" and kind == "Quiz": continue
                if m["n"] == 10: continue
                P.append(f'{{% file src="{A}/{o}" %}}\n{label} ({wk(m)})\n{{% endfile %}}\n')
P.append("*Quizzes are posted as questions only. Answers are discussed in class.*")
w("projects-and-assessments.md", "\n".join(P))

w("course-information/syllabus.md", f"""
# Syllabus Summary

**CHEG 470/670: Sustainable Energy Systems** · Fall 2025 · Bucknell University

**Instructor:** [Prof. Jude A. Okolie]({PROFILE}) · **Class:** MWF 1:00–1:50 pm, Dana 213

{{% file src="../{A}/syllabus.pdf" %}}
Full course syllabus (PDF)
{{% endfile %}}

## Course description

This interdisciplinary course introduces the principles of sustainable development and sustainable engineering, with an emphasis on energy systems. It looks at global resource reserves, environmental challenges and the need to transform how energy is produced and used, all through a systems-level lens.

It has two themes. The first is life cycle assessment (LCA) for evaluating and reducing the environmental impacts of products and processes. The second is a close look at current and emerging energy systems, from resource extraction to end use. Students use public-domain tools such as openLCA to practise streamlined LCA, carbon, water and energy footprinting, economic assessment, and mass and energy balances.

## Course learning objectives

By the end of the course you will be able to:

1. Explain key sustainability challenges and the concept of wicked problems in global energy and environmental systems.
2. Demonstrate a foundational understanding of energy principles: forms, units, conversions and the laws of thermodynamics.
3. Apply energy and carbon accounting methods (EIA conventions, LCA-based approaches) to quantify energy use and greenhouse-gas emissions.
4. Evaluate patterns of energy supply and demand, distinguishing fossil from renewable sources across industrial and residential sectors.
5. Compare the technical, environmental and economic aspects of wind, solar, hydropower, marine, geothermal and biomass energy.
6. Interpret the role of energy policy and markets in promoting or inhibiting sustainable technologies.
7. Perform streamlined LCAs and use LCA tools such as openLCA.
8. Use sustainability metrics and mass and energy balances to design solutions for industrial decarbonization.
9. Communicate professionally about energy, sustainability and environmental challenges using systems thinking.

## Textbook

F. Kreith, *Principles of Sustainable Energy Systems*, 2nd ed., CRC Press. Weekly chapter readings are listed on each week's page. Lecture notes are provided by the instructor.

## Software

[openLCA](https://www.openlca.org/download/) (free). Install it before Week 10.
""")

rows = []
for m in WEEKS:
    mats = "<br>".join(f"{l}" for o, l, k in m["out"] if k in ("Lecture", "Workbook", "Project brief", "Quiz"))
    rows.append(f"| {modlabel(m) if m['mod'] in (0,6) else 'Module ' + str(m['mod'])} | {m.get('weeks', m['n'])} | [**{m['title']}**]({m['slug']}.md) | {mats or '—'} | {len(m['videos']) or '—'} |")

w("README.md", f"""
---
cover: .gitbook/assets/cover.png
coverY: 0
layout:
  cover:
    visible: true
    size: hero
---

# Welcome

**Fall 2025 · Bucknell University · Department of Chemical Engineering**

**Instructor:** [Prof. Jude Okolie]({PROFILE}), Assistant Professor of Chemical Engineering

The shift to sustainable energy is one of the defining engineering challenges of our time. It touches climate change, resource scarcity, economic development and environmental justice. This course gives you the tools to judge energy systems on all of these fronts: the economics of generation, the physics and engineering of fossil and renewable technologies, and life cycle assessment of the environmental cost of products and processes.

{{% hint style="info" %}}
This course book collects the Fall 2025 lectures, workbooks, case studies, quizzes and project briefs, organized week by week following the syllabus schedule. Each week also links public videos that support the topics.
{{% endhint %}}

## Course at a glance

| | |
|---|---|
| **Course** | CHEG 470/670: Sustainable Energy Systems |
| **Format** | 5 modules over 14 weeks · lectures, case studies, in-class activities, site visits, individual and team projects |
| **Textbook** | Kreith, *Principles of Sustainable Energy Systems*, 2nd ed. (CRC Press) |
| **Software** | openLCA (free) |

## Schedule

| Module | Week | Topic | Key materials | Videos |
|---|---|---|---|---|
{chr(10).join(rows)}

## Start here

1. Read the [Syllabus Summary](course-information/syllabus.md) and [Projects and Assessments](projects-and-assessments.md).
2. Work through the weeks in order: readings first, then lectures and workbooks, then the videos and quiz.
3. Install openLCA before the life cycle assessment weeks.

## About the instructor

**Jude Okolie** is an Assistant Professor of Chemical Engineering at Bucknell University. Learn more about his teaching and research on his [personal website]({PROFILE}).
""")

S = ["# Table of contents\n", "* [Welcome](README.md)\n", "## Course Information\n",
     "* [Syllabus Summary](course-information/syllabus.md)", "* [Projects and Assessments](projects-and-assessments.md)\n"]
cur = None
for m in WEEKS:
    if m["mod"] != cur:
        cur = m["mod"]; S.append(f"\n## {modlabel(m)}\n")
    S.append(f"* [{wk(m)}: {m['title']}]({m['slug']}.md)")
w("SUMMARY.md", "\n".join(S))
w(".gitbook.yaml", "root: ./\n\nstructure:\n  readme: README.md\n  summary: SUMMARY.md")
w("gitbook-docs.yaml", """
$schema: https://api.gitbook.com/gitbook-docs.yaml
site:
  title: "CHEG 470/670: Sustainable Energy Systems"
  structure:
    - type: space
      key: space-cheg470-course-book
      title: CHEG 470/670 Course Book
      path: course
      default: true
      content:
        directory: ./
""")
print("weeks", len(WEEKS), "pdfs", len(plan), "videos", sum(len(m["videos"]) for m in WEEKS))
