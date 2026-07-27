# Personal Expense Tracker with Data Visualization

A Python desktop app for tracking income and expenses, with visual charts and validated user input (Tkinter + Matplotlib).

## Features

- **Simple onboarding** — enter your name and preferred currency (₹ or $) to get started
- **Income & expense tracking** — log your total income, then add individual expenses with amount, category, and date
- **Input validation** — name and numeric fields are validated as you type; dates are checked against real calendar rules and can't be set in the future or more than 10 years in the past
- **Recent entries view** — see your last 5 expense entries at a glance
- **Visual charts** — click through three charts in a dedicated window using Next/Previous buttons:
  - Expense breakdown by category (pie chart, with small categories grouped into "Other" for readability)
  - Savings vs. expenses overview (relative to total income)
  - Income / Expenses / Savings comparison (bar chart)

## Built With

- Python
- Tkinter (GUI)
- Matplotlib (charts)

## Getting Started

### Prerequisites

- Python 3.10 or above

### Installation

1. Clone this repository
   ```
   git clone https://github.com/DasariRishika/Personal-Expense-Tracker.git
   cd Personal-Expense-Tracker
   ```

2. (Optional but recommended) Create and activate a virtual environment
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies
   ```
   pip install -r requirements.txt
   ```

### Running the App

```
python expense_tracker.py
```

## Usage

1. Enter your name and select a currency, then click **Start Tracking**
2. Enter your total income and submit
3. Add expenses one at a time with an amount, category, and date
4. Click **Show Charts** at any point to see a visual breakdown of your income, expenses, and savings

## License

This project is open source and available for personal use.