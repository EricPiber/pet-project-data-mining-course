import matplotlib.pyplot as plt
import seaborn as sns

OUTPUT_DIR = "outputs/figures"


def plot_daily_usage(daily, stats):
    """Plot daily prompts against the 15-prompt benchmark."""

    fig, ax = plt.subplots(figsize=(11, 5))

    ax.plot(
        daily.index,
        daily.values,
        marker="o",
        label="Daily prompts",
    )

    ax.axhline(
        y=15,
        linestyle="--",
        label="15 prompts/day benchmark",
        color="green",
    )

    ax.axhline(
        y=stats["calendar_daily_average"],
        linestyle="--",
        label="Calendar daily average",
        color="purple",
    )

    ax.set_title("Daily Generative AI Usage")
    ax.set_xlabel("Date")
    ax.set_ylabel("Number of prompts")
    ax.legend()
    ax.grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR + "/figure_1_daily_usage.png", dpi=300)
    plt.close(fig)


def plot_assistant_satisfaction(assistant_stats):
    """Compare mean satisfaction across assistants."""

    fig, ax = plt.subplots(figsize=(8, 5))

    assistants = assistant_stats.index
    means = assistant_stats["mean"]

    # colors for each assistant
    palette = {"ChatGPT": "black", "Gemini": "blue", "Siri AI": "gray"}

    colors = [palette[a] for a in assistants]

    bars = ax.bar(assistants, means, color=colors)

    ax.bar_label(
        bars,
        labels=[
            f"{mean:.2f}\n(n={count})"
            for mean, count in zip(means, assistant_stats["count"])
        ],
        padding=4,
    )

    ax.set_title("Average Satisfaction by AI Assistant")
    ax.set_xlabel("AI Assistant")
    ax.set_ylabel("Mean satisfaction (1-10)")
    ax.set_ylim(0, 11)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR + "/figure_2_assistant_satisfaction.png", dpi=300)
    plt.close(fig)


def plot_category_analysis(category_counts, best_assistant):
    """Show category popularity and its highest-rated assistant."""

    counts = category_counts["count"].sort_values()

    assistants = best_assistant.loc[counts.index, "Assistant"]
    means = best_assistant.loc[counts.index, "mean"]
    sample_sizes = best_assistant.loc[counts.index, "count"]

    # colors for each assistant
    palette = {"ChatGPT": "black", "Gemini": "blue", "Siri AI": "gray"}

    colors = [palette[a] for a in assistants]

    fig, ax = plt.subplots(figsize=(11, 7))

    bars = ax.barh(counts.index, counts.values, color=colors)

    # annotate the best assistant and its sample size, plus the total sample size for that category
    for bar, assistant, mean, n in zip(bars, assistants, means, sample_sizes):
        note = f"{assistant}: {mean:.2f} (n={n}{" - LOW" if n < 5 else ""}) (total={bar.get_width()})"

        ax.text(
            bar.get_width() + 1,
            bar.get_y() + bar.get_height() / 2,
            note,
            va="center",
            fontsize=8,
        )

    ax.set_xlim(0, counts.max() * 2.0)
    ax.set_title("Category Popularity and Best-Rated Assistant")
    ax.set_xlabel("Number of interactions")
    ax.set_ylabel("Category")
    ax.grid(axis="x", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR + "/figure_3_category_analysis.png", dpi=300)
    plt.close(fig)


def plot_boxplot_satisfaction(df):
    """Create boxplot to analyze assistant satisfaction"""
    fig, ax = plt.subplots(figsize=(8, 5))

    order = (
        df.groupby("Assistant")["Satisfaction"]
        .mean()
        .sort_values(ascending=False)
        .index
    )

    palette = {"ChatGPT": "black", "Gemini": "blue", "Siri AI": "gray"}

    sns.boxplot(
        data=df,
        y="Assistant",
        x="Satisfaction",
        hue="Assistant",
        palette=palette,
        order=order,
        ax=ax,
    )

    ax.set_xlim(0, 11)
    ax.set_xlabel("Satisfaction (1-10)")
    ax.set_ylabel("Assistant")
    ax.set_title("Satisfaction distribution by assistant")

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR + "/figure_4_boxplot_satisfaction.png", dpi=300)
    plt.close(fig)
