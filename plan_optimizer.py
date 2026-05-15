import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# --- Read the CSV data ---
df_users = pd.read_csv('user_usage.csv')

# --- Create an in-memory database ---
conn = sqlite3.connect(':memory:')
df_users.to_sql('users', conn, index=False)

# --- SQL query that calculates cost under three plans ---
query = '''
SELECT 
    user_id,
    calls_min,
    sms_count,
    data_mb,
    budget_kyat,

    CASE
        WHEN calls_min > 200 THEN 5000 + (calls_min - 200)*20
        ELSE 5000
    END
    +
    CASE
        WHEN sms_count > 100 THEN (sms_count - 100)*10
        ELSE 0
    END
    +
    CASE
        WHEN data_mb > 3000 THEN (data_mb - 3000)*5
        ELSE 0
    END
    AS cost_planA,

    CASE
        WHEN calls_min > 500 THEN 10000 + (calls_min - 500)*15
        ELSE 10000
    END
    +
    0
    +
    CASE
        WHEN data_mb > 10000 THEN (data_mb - 10000)*5
        ELSE 0
    END
    AS cost_planB,

    calls_min*30 + sms_count*15 + data_mb*5 AS cost_payg

FROM users
'''

df = pd.read_sql_query(query, conn)

# --- Recommend the best affordable plan ---
def recommend(row):
    plans = {
        'Plan A (Basic Saver)': row['cost_planA'],
        'Plan B (Super Value)': row['cost_planB'],
        'Pay-As-You-Go': row['cost_payg']
    }
    affordable = {k: v for k, v in plans.items() if v <= row['budget_kyat']}
    if not affordable:
        return 'Over budget', None, None
    best_plan = min(affordable, key=affordable.get)
    best_cost = affordable[best_plan]
    max_cost = max(affordable.values())
    savings = max_cost - best_cost
    return best_plan, best_cost, savings

df[['Recommended Plan', 'Monthly Cost (Ks)', 'Savings (Ks)']] = df.apply(
    lambda row: pd.Series(recommend(row)), axis=1
)

# --- Show results ---
print("\n📱 Myanmar Mobile Plan Optimizer – Recommendations\n")
print(df[['user_id', 'budget_kyat', 'Recommended Plan', 'Monthly Cost (Ks)', 'Savings (Ks)']].to_string(index=False))

# --- Save to CSV ---
df[['user_id', 'Recommended Plan', 'Monthly Cost (Ks)']].to_csv('plan_recommendations.csv', index=False)
print("\n✅ Results saved to plan_recommendations.csv")

# --- Bar chart ---
plan_counts = df['Recommended Plan'].value_counts()
plan_counts.plot(kind='bar', color=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D'])
plt.title('Recommended Plans for Users')
plt.xlabel('Plan')
plt.ylabel('Number of Users')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('plan_distribution.png')
plt.show()
print("📊 Chart saved as plan_distribution.png")