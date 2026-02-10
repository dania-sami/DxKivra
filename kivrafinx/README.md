# KivraFinX – Financial Data Engineering Demo

Hi, I am Dania and this is a small, end-to-end project I built specifically for the **Financial Data Engineer** role at **Kivra**.

My goal with KivraFinX is to show how I think about finance as software: automated, auditable and designed so that people can focus on decisions instead of spreadsheets.

---

## 1. What this project does

KivraFinX simulates a very small version of an automation-first finance function:

1. **Load raw transactions** from `data/raw_transactions.csv`  
2. **Run code-based controls** instead of manual checks  
   - duplicate transaction IDs  
   - missing cost centre  
   - unexpected negative amounts  
3. **Generate journal entries** from business transactions using explicit, readable mapping rules  
4. **Detect unusual transactions** with an IsolationForest model (applied AI where it can actually help)  
5. **Produce a markdown summary report** with high-level figures and revenue by cost centre

Everything is written so it is easy to follow and extend. There are no hidden notebooks or manual steps – one command runs the whole mini “month-end close”.

---

## 2. How to run the demo

```bash
# 1. Create and activate a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate    # On Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the pipeline
python -m src.cli
```

After running the command, you will find the outputs in the `output/` folder:

- `journal_entries.csv` – generated debit / credit lines  
- `control_flags.csv` – potential data quality and control issues  
- `anomalies.csv` – transactions flagged as unusual by the model  
- `summary_report.md` – a short narrative summary of the run  

The sample data is intentionally tiny so it is easy to inspect, but the code is written so it can scale to larger datasets.

---

## 3. Design choices

A few things I wanted to highlight:

- **Transparent logic** – the business rules for mapping transactions to accounts are defined in one place, in code, and can be version-controlled.  
- **Code-based controls** – instead of manual checks in spreadsheets, I turn them into reusable functions that can run continuously.  
- **Applied AI, not hype** – the anomaly detection is deliberately small, but it shows how an ML model can support finance by highlighting transactions that deserve a closer look.  
- **Auditability** – every step produces explicit artefacts (CSV files and a markdown report) that can be traced and reasoned about.

---

## 4. Possible next steps

If I had more time, here is how I would extend this:

- Connect to a real data warehouse instead of a CSV file  
- Add a proper chart of accounts and support for multiple ledgers  
- Build a small dashboard on top of the outputs for real-time monitoring  
- Add tests around the control rules and journal logic

---

Thank you for taking the time to look at this project.  
I would be happy to walk through the code and discuss how this approach could fit into Kivra’s automation-first finance vision.

— Dania