# Myanmar Mobile Plan Optimizer

A small Python + SQL decision-support tool that recommends the cheapest
mobile plan for users based on their calling, SMS, and data usage.

## Motivation
While working as an MIS Coordinator at ATOM Myanmar, I saw how much
customer usage data flows through a telecom company. I built this tool
to simulate the process of turning raw usage numbers into a clear,
actionable business recommendation – exactly the kind of bridging
between business and technology that I want to pursue in my degree.

## How It Works
1. `user_usage.csv` contains simulated data for 10 users.
2. The Python script loads the data into an SQLite database.
3. A single SQL query calculates the monthly cost for each user under
   three plans:
   - Plan A (Basic Saver)
   - Plan B (Super Value)
   - Pay-As-You-Go
4. Python logic selects the most affordable plan that stays within
   the user's budget.
5. Results are printed, saved to a CSV, and shown in a bar chart.

## Technologies Used
- Python (pandas, matplotlib)
- SQL (SQLite)

## How to Run
1. Clone this repository or download the files.
2. Install dependencies: `pip install pandas matplotlib`
3. Run: `python plan_optimizer.py`
4. Check `plan_recommendations.csv` and `plan_distribution.png`.

## Sample Output
| User ID | Budget (Ks) | Recommended Plan      | Monthly Cost | Savings |
|---------|-------------|-----------------------|--------------|---------|
| U001    | 15,000      | Plan B (Super Value)  | 10,000 Ks    | 2,500 Ks|
| U009    | 3,000       | Pay-As-You-Go         | 1,800 Ks     | –       |

## What I Learned
- Designing business logic and translating it into SQL.
- Using Python to automate a decision-support workflow.
- Visualizing data with matplotlib.
- Structuring a small project from data to insight.