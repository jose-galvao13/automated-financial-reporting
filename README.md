# 🧾 Automated Financial Reporting Engine (SNC)

### 📋 Overview
A specialized **ETL (Extract, Transform, Load) solution** designed to automate the "Month-End Close" process for Financial Controllers and Auditors.
Instead of manual Excel manipulation—which is prone to copy-paste errors—this engine ingests raw **Trial Balance** data from ERPs, applies accounting logic mapping (SNC/GAAP), validates the fundamental accounting equation, and outputs audit-ready Financial Statements into a dynamic Power BI Dashboard.

---

### 🚀 Key Features

*   **Smart Data Ingestion:** Automated Python script that reads raw CSV/Excel Trial Balances, handling regional formatting issues (e.g., European '1.000,00' vs US formats) and cleaning currency symbols.
*   **Dynamic Account Mapping:** Classifies thousands of General Ledger accounts into reporting lines (Assets, Liabilities, P&L) based on an external Excel configuration file, allowing for easy updates without changing the code.
*   **Automatic Audit Algorithm:** Built-in validation logic that mathematically verifies the accounting equation (`Assets = Liabilities + Equity`). If the discrepancy is > €0.01, the pipeline halts and alerts the user, ensuring data integrity.
*   **CFO Dashboard:** A Power BI interface featuring dynamic Income Statements with correct sign handling (Revenue as positive, Expenses as negative), Balance Sheet drill-downs, and real-time KPIs (Liquidity, Autonomy).

---

### 🛠️ Tech Stack

| Category | Technologies |
| :--- | :--- |
| **Core & Logic** | ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white) `Pandas` `NumPy` |
| **Configuration** | ![Excel](https://img.shields.io/badge/Excel-Advanced-217346?style=flat&logo=microsoft-excel&logoColor=white) (Mapping Rules) |
| **Visualization** | ![Power Bi](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=flat&logo=powerbi&logoColor=black) `DAX` |
| **Process** | ETL Pipelines, Financial Modeling, Audit Logic |
