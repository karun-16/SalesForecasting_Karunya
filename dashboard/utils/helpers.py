def get_best_model(metrics_df):
    if metrics_df.empty:
        return "N/A"
    try:
        # Use MAPE (%) as per user instruction for Notebook logic match
        if 'MAPE (%)' in metrics_df.columns:
            best = metrics_df.loc[metrics_df['MAPE (%)'].idxmin()]
        else:
            best = metrics_df.iloc[0]
        return best['Model']
    except Exception:
        return "N/A"
