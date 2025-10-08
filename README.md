<div align="center">

# Experts Council – Weekly Unanswered Questions Digest

Automated retrieval of new and aging unanswered Community questions from Snowflake, expert-to-topic matching, and generation of Outlook‑ready personalized email digests (with hidden clickable question titles).

</div>

---

## 🔍 Overview
This repository powers the Experts Council weekly outreach. It pulls unanswered questions from the CyberArk Community (recent & aging), groups them by product/topic, maps them to registered experts, and produces individualized email bodies where each question title is a clickable hyperlink (the raw URL is hidden when pasted into Outlook thanks to HTML `<a>` formatting).

> IMPORTANT: The current production workflow lives in the notebook `src/tests.ipynb` (name retained from iteration history). It bundles: data extraction, transformation, email body assembly, link formatting, and CSV export.

---
## 📁 Project Structure
```
├── src/
│   ├── __init__.py
│   ├── snowflake_connector.py      # Snowflake connection helper (env‑based)
│   ├── extractor.py                # Generic query → DataFrame utility
│   └── tests.ipynb                 # Production workflow (digest generation)
├── data/
│   ├── experts_data.csv            # Expert roster (email, name, topics_list)
│   ├── Experts_Council_interest_form_responses.csv  # Source signup data
│   └── (generated email export CSVs – ignored via .gitignore)
├── requirements.txt
├── .gitignore
└── README.md
```

---
## ⚙️ Setup
1. (Optional) Create & activate a virtual environment.
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Provide Snowflake credentials via environment variables or a local (untracked) `.env` file (see below).
4. Open `src/tests.ipynb` in VS Code / Jupyter and run cells top→bottom.

---
## 🔑 Environment Variables
`snowflake_connector.py` expects the standard Snowflake connection parameters. Supply them through your shell or a `.env` file (NOT committed):

```
SNOWFLAKE_ACCOUNT=xxxx
SNOWFLAKE_USER=xxxx
SNOWFLAKE_PASSWORD=xxxx
SNOWFLAKE_WAREHOUSE=xxxx
SNOWFLAKE_DATABASE=MAIN_DB
SNOWFLAKE_SCHEMA=MAIN
SNOWFLAKE_ROLE=xxxx
```

Add a sanitized `.env.example` if you plan to distribute internally.

---
## 🧠 Data & Domain Logic
| Component | Purpose |
|-----------|---------|
| New unanswered query | Questions with no best comment in the last 7 days |
| Old unanswered query | Questions older than 30 days still without response |
| Product grouping | Large CASE expression in notebook (can be externalized later) |
| Expert mapping | Each expert row contains a `topics_list` (stringified Python list) |

The notebook builds two dictionaries: `new_unanswered_questions_links` and `old_unanswered_questions_links` keyed by product group → list of `[link, title]` pairs.

---
## ✉️ Email Generation Flow (In Notebook)
1. Fetch & normalize question sets (new + old).
2. Group by product group.
3. Load `experts_data.csv` (must contain at least: `email`, `name`, `topics_list`).
4. For each expert:
   - Filter relevant questions based on their topics.
   - Truncate titles (first ~5 words + ellipsis) for readability.
   - Build a personalized body.
5. Clean text (replace smart quotes, normalize encoding).
6. Convert markdown `[Title](URL)` links to HTML `<a href="URL">Title</a>` so Outlook hides raw URLs.
7. Export a CSV with columns: `To`, `Subject`, `Body`, `Instructions`, `content_length`, `generated_at`.

> Pasting the `Body` into a new Outlook message preserves clickable titles only.

---
## 📤 Output Files
Generated email CSVs are written under `data/` and ignored by Git. Filenames follow:
```
experts_emails_html_YYYY_MM_DD_HH_MM_SS.csv
```
If you need to archive a specific run, manually rename or move it outside the ignored pattern.

---
## 🧪 Running Just the Extraction Programmatically
Although the production flow resides in the notebook, you can reuse the extractor directly:
```python
from src.extractor import extract_data_as_dataframe

df = extract_data_as_dataframe("SELECT 1 AS TEST_COL")
print(df)
```

---
## 🗂 Updating Expert Data
Edit `data/experts_data.csv` with these required columns:
| Column | Description |
|--------|-------------|
| email | Recipient address |
| name | Full name (first word used for salutation) |
| topics_list | Stringified Python list of product groups (e.g. "['EPM','Identity']") |

Consistency between `topics_list` values and the CASE mappings is essential.

---
## 🚀 Suggested Automation (Future)
| Idea | Notes |
|------|-------|
| Parameterize queries | Move large CASE + queries into a dedicated `queries.py` module |
| Scheduled run | Use GitHub Actions or internal scheduler to execute notebook via `papermill` |
| Email send | Integrate SMTP / Graph API to send directly instead of manual copy/paste |
| Alerting | Slack / Teams notification when old unanswered count exceeds threshold |
| QA checks | Add unit tests for product mapping & topic matching |

---
## 🔐 Security Considerations
* Never commit credentials. `.gitignore` already excludes typical secret patterns.
* Review generated HTML before sending (avoid injection if future user input is added).
* Limit Snowflake role permissions to read-only on required tables.

---
## 🛠 Troubleshooting
| Symptom | Fix |
|---------|-----|
| Garbled characters (â€™) | `clean_text` handles re-encoding—rerun earlier cells |
| Links show raw URL in Outlook | Ensure you're pasting from the HTML‑converted export (Body column) |
| Empty expert digest | Confirm expert topics overlap with product groups in dataset |
| PermissionError writing CSV | File open in Excel—close it & rerun export cell |

---
## ✅ Quick Start Recap
```powershell
pip install -r requirements.txt
# (Set Snowflake env vars or create .env)
# Open VS Code → run all cells in src/tests.ipynb
# Open generated data/experts_emails_html_*.csv → copy Body → paste into Outlook
```

---
## 📄 License / Internal Use
Internal operational tooling; add a LICENSE if distribution scope changes.

---
## 📬 Contact / Ownership
For workflow/process questions: Sofia / Juli (program owners).
For technical adjustments: open an internal ticket or propose a PR.

---
### Changelog Snapshot
* 2025-09: Added HTML link conversion & encoding normalization.
* 2025-10: Consolidated production pipeline into `tests.ipynb` and formalized README.

---
_If you’d like this notebook logic refactored into a pure Python module + CLI, open an issue and outline desired invocation pattern._

