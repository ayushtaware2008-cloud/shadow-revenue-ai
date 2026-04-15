def analyze_data(df):
    insights = []

    # Revenue check
    if 'revenue' in df.columns:
        avg_revenue = df['revenue'].mean()
        if avg_revenue < 60000:
            insights.append("Revenue is below optimal level. Consider increasing prices or marketing.")

    # Cost check
    if 'cost' in df.columns and 'revenue' in df.columns:
        cost_ratio = df['cost'].sum() / df['revenue'].sum()
        if cost_ratio > 0.7:
            insights.append("High cost detected. Reduce operational expenses to increase profit.")

    # Customer trend
    if 'customers' in df.columns:
        if df['customers'].iloc[-1] < df['customers'].iloc[0]:
            insights.append("Customer drop detected. Improve retention strategies.")

    # Profit check
    if 'revenue' in df.columns and 'cost' in df.columns:
        profit = df['revenue'] - df['cost']
        if profit.mean() < 20000:
            insights.append("Profit margins are low. Optimize pricing and reduce unnecessary costs.")

    insights.append("Focus on top-performing products to maximize revenue.")

    return insights