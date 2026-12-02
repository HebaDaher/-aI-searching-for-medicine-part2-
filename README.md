# AI Medicine Recommender (Part 2)

**A knowledge-based recommender that combines logic programming with a web app.** The user enters several symptoms, and a **Prolog** knowledge base scores each medicine by how many of the symptoms it treats. A **Flask** web app shows the top matches and logs every recommendation to **SQLite**.

Programming paradigms course project. This is the extended version of [Part 1](https://github.com/HebaDaher/ai-searching-for-medicine-).

> ⚠️ Educational project only. The knowledge base is a small demo, and its results are **not medical advice**. The prices, stores and "Buy now" links are simulated.

## How it works

```mermaid
flowchart LR
    U[Browser form<br/>symptoms] -->|POST /recommend| F[Flask app<br/>ai_medicine_bot.py]
    F -->|"recommend_medicines([fever,cough], M, Score)"| P[Prolog knowledge base<br/>med_knowledge.pl]
    P -->|medicine + score| F
    F -->|top 7 by score| U
    F -->|log| D[(SQLite<br/>medicine.db)]
```

- **Knowledge base (`med_knowledge.pl`):** facts like `treats(paracetamol, [fever, headache]).` and rules that count how many of the given symptoms each medicine treats (`match_count/3`, using negation as failure `\+`).
- **Web app (`ai_medicine_bot.py`):** turns each symptom into a safe Prolog atom ("sore throat" → `sore_throat`) and rejects anything else, so user input can never inject Prolog code. It then queries the knowledge base with PySwip, ranks the results and logs them.

## Part 1 → Part 2

| | Part 1 | Part 2 |
|---|---|---|
| Input | one symptom | several symptoms (comma-separated) |
| Matching | any medicine that treats it | medicines **ranked by match score** |
| Knowledge base | 5 medicines | 8 medicines |
| Storage | none | SQLite log of every recommendation |

## Run it

Requires [SWI-Prolog](https://www.swi-prolog.org/download/stable) (needed by PySwip) and Python 3.

```bash
pip install -r requirements.txt
python3 ai_medicine_bot.py
# open http://127.0.0.1:5050 and try: fever, headache, sore throat
```

## Project structure

```
ai_medicine_bot.py     Flask app + Prolog queries + SQLite logging
med_knowledge.pl       Prolog facts and rules
templates/index.html   page and front-end script
static/style.css       styles
medicine.db            sample log database
```

## Links

- **Repository:** https://github.com/HebaDaher/-ai-searching-for-medicine-part2-
- **Part 1:** https://github.com/HebaDaher/ai-searching-for-medicine-
- **Author:** [Heba Daher](https://github.com/HebaDaher) · Computer Science, Canadian University Dubai

## More projects by Heba

- [VERA](https://github.com/HebaDaher/vera-study): graduation project: verifiable, human-confirmed AI-assisted research data analysis (study tool + prototypes)
- [Square POS Sales](https://github.com/HebaDaher/square-pos-showcase): multi-shop sales and expense platform on Square, with live sync, MFA, an audit trail and 200+ tests
- [Meal Planner & Ingredient Checker](https://github.com/HebaDaher/meal-planner): HCI project: allergen and sugar checking for real packaged food, with usability tracking
- [SheetSender](https://github.com/HebaDaher/sheetsender): hosted web app that sends consented customers email or WhatsApp messages from one Excel file per shop
- [Independent Set](https://github.com/HebaDaher/independentset): NP-completeness proof and greedy vs brute-force visualizer
- [0/1 Knapsack Visualizer](https://github.com/HebaDaher/01knapsack): animated dynamic-programming table, traceback and greedy counterexample
- [HCI Study Tool](https://github.com/HebaDaher/hci-study): interactive lessons on business-function analysis and screen design
- [File Transfer Application](https://github.com/HebaDaher/file-transfer-application): TCP client/server for uploading, downloading and listing files
- [Configurable FSM in VHDL](https://github.com/raafehmd/BCS-307-Digital-Systems-Project) (team project, BCS 307 Digital Systems): ROM-driven finite-state-machine core with four controllers. I worked on the vending-machine controller and its testbench, the traffic-light testbench and the configuration ROM
- [StreamVault](https://github.com/HebaDaher/StreamVault) (team project, Database course, Spring 2026): streaming and analytics web app with Java Servlets/JSP, MySQL and MongoDB. Original repository by Sara Ammar
