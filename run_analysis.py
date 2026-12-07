from src.data import load_data
from src.analysis import daily_usage, assistant_satisfaction, category_analysis
from src.visualizations import (
    plot_daily_usage,
    plot_assistant_satisfaction,
    plot_category_analysis,
    plot_boxplot_satisfaction,
)


def main():

    # loading data
    df = load_data()

    print(f"\nTotal interactions: {len(df)}")

    # daily usage analysis
    daily, daily_usage_stats = daily_usage(df)

    print("\nDAILY USAGE:")
    for metric, value in daily_usage_stats.items():
        print(f"{metric}: {value:.2f}")

    # assistant satisfaction
    assistant_stats = assistant_satisfaction(df)

    print("\nASSISTANT SATISFACTION:")
    print(assistant_stats.round(2))

    # category analysis
    category_counts, category_assistant, best_assistant = category_analysis(df)

    print("\nCATEGORY POPULARITY:")
    print(category_counts.round(2))

    print("\nBEST ASSISTANT BY CATEGORY:")
    print(best_assistant[["Assistant", "count", "mean"]].round(2))

    # saving numerical results
    tables_dir = "outputs/tables"
    daily.rename("n_prompts").to_csv(tables_dir + "/daily_usage.csv")
    assistant_stats.to_csv(tables_dir + "/assistant_satisfaction.csv")
    category_counts.to_csv(tables_dir + "/category_usage.csv")
    category_assistant.to_csv(
        tables_dir + "/category_assistant_satisfaction.csv", index=False
    )
    best_assistant.to_csv(tables_dir + "/best_assistant_by_category.csv")

    # generating figures
    plot_daily_usage(daily, daily_usage_stats)
    plot_assistant_satisfaction(assistant_stats)
    plot_category_analysis(category_counts, best_assistant)
    plot_boxplot_satisfaction(df)

    print("\nAnalysis completed!\n")


if __name__ == "__main__":
    main()
