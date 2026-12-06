import pandas as pd


def daily_usage(df):
    """Calculate daily prompt counts and usage statistics."""

    daily = df.groupby(df["Timestamp"].dt.normalize()).size()  # grouping by days

    calendar = pd.date_range(
        daily.index.min(), daily.index.max()
    )  # full calendar creation

    daily = daily.reindex(
        calendar
    )  # reindexing, setting to nan when day not in daily (no prompt that day)
    daily.index.name = "Date"

    stats = {
        "total_prompts": len(df),
        "calendar_days": len(daily),
        "active_days": int(daily.notna().sum()),
        "inactive_days": int(daily.isna().sum()),
        "calendar_daily_average": len(df) / len(daily),
        "active_daily_average": daily.mean(),
        "maximum_daily_prompts": daily.max(),
        "daily_std": daily.std(),
        "days_above_15": int((daily > 15).sum()),
        "active_days_above_15_pct": (daily > 15).sum() / daily.notna().sum() * 100,
    }

    return daily, stats


def assistant_satisfaction(df):
    """Calculate satisfaction statistics by assistant."""

    return (
        df.groupby("Assistant")["Satisfaction"]
        .agg(
            count="count",
            mean="mean",
            median="median",
            std="std",
            minimum="min",
            maximum="max",
        )
        .sort_values("mean", ascending=False)
    )


def category_analysis(df):
    """Analyze category popularity and assistant satisfaction."""

    category_counts = (
        df["Category"]
        .value_counts()  # dict where key = category values, values = count
        .rename_axis("Category")
        .to_frame("count")  # values as dataframe
    )

    category_counts["percentage"] = (
        category_counts["count"] / len(df) * 100
    )  # adding column

    category_assistant = (
        df.groupby(["Category", "Assistant"])["Satisfaction"]
        .agg(count="count", mean="mean")
        .reset_index()
    )  # satisfaction for each pair of category and assistant

    best_assistant = (
        category_assistant.sort_values(
            ["Category", "mean", "count"], ascending=[True, False, False]
        )
        .drop_duplicates("Category")  # to only keep the best one for each category
        .set_index("Category")
    )  # highest average satisfaction for each category

    return category_counts, category_assistant, best_assistant
