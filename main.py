import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Number of users
num_users = 500
# Generate synthetic user data
data = {
    'user_id': range(1, num_users + 1),
    'sessions': np.random.poisson(lam=5, size=num_users),  # Number of sessions per user
    'days_active': np.random.randint(1, 31, size=num_users), # Days active in the last month
    'avg_session_duration': np.random.normal(loc=20, scale=5, size=num_users), # Average session duration in minutes
    'features_used': np.random.randint(1, 6, size=num_users), # Number of app features used
    'churned': np.random.binomial(1, 0.2, size=num_users) # Churn status (1: churned, 0: not churned)
}
df = pd.DataFrame(data)
# --- 2. Data Cleaning and Feature Engineering ---
# (In a real-world scenario, this would involve handling missing values, outliers, etc.)
df['avg_session_duration'] = df['avg_session_duration'].clip(lower=0) # Ensure non-negative session durations
# --- 3. Analysis ---
# Explore relationship between features and churn using correlation and t-tests
correlation_matrix = df.corr()
print("Correlation Matrix:\n", correlation_matrix)
# Perform t-tests to compare means of features between churned and non-churned users
t_test_results = {}
for col in ['sessions', 'days_active', 'avg_session_duration', 'features_used']:
    group1 = df[df['churned'] == 0][col]
    group2 = df[df['churned'] == 1][col]
    t_statistic, p_value = stats.ttest_ind(group1, group2)
    t_test_results[col] = {'t-statistic': t_statistic, 'p-value': p_value}
print("\nT-test Results:\n", t_test_results)
# --- 4. Visualization ---
# Visualize the relationship between features and churn
plt.figure(figsize=(12, 8))
sns.pairplot(df, hue='churned', vars=['sessions', 'days_active', 'avg_session_duration', 'features_used'])
plt.suptitle('Pairplot of Features and Churn Status', y=1.02)
plt.tight_layout()
plt.savefig('pairplot.png')
print("Plot saved to pairplot.png")
#Visualize churn rate
plt.figure(figsize=(8,6))
sns.countplot(x='churned', data=df)
plt.title('Churn Rate')
plt.xlabel('Churned (0: No, 1: Yes)')
plt.ylabel('Number of Users')
plt.savefig('churn_rate.png')
print("Plot saved to churn_rate.png")
# --- 5. Reactivation Strategy Suggestions (Based on Analysis) ---
# (This section would involve interpreting the results and suggesting specific reactivation strategies.  For example, if users with low average session duration churn more often, a strategy could focus on improving app engagement and providing more engaging content.)
# ... (Add your insights and strategy suggestions here based on the analysis above) ...
print("\nAnalysis Complete.  See generated plots for visualizations.")