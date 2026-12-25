
import pandas as pd
from pathlib import Path

# Load fund performance data
data_folder = Path(__file__).parent / "data" / "processed"

performance = pd.read_csv(
    data_folder / "scheme_performance_cleaned.csv"
)

# Risk appetite mapping
risk_mapping = {
    "Low": ["Low"],
    "Moderate": ["Moderate"],
    "High": ["High", "Moderately High", "Very High"]
}


def recommend_funds(risk_appetite):

    risk_appetite = risk_appetite.strip().title()

    if risk_appetite not in risk_mapping:
        print("Invalid risk appetite!")
        print("Choose Low, Moderate, or High.")
        return

    matching_grades = risk_mapping[risk_appetite]

    recommendations = performance[
        performance["risk_grade"].isin(matching_grades)
    ].copy()

    recommendations = recommendations.dropna(
        subset=["sharpe_ratio"]
    )

    recommendations = recommendations.sort_values(
        "sharpe_ratio",
        ascending=False
    ).head(3)

    print(f"\nTop 3 Fund Recommendations for {risk_appetite} Risk Appetite")
    print("-" * 75)

    if recommendations.empty:
        print("No matching funds found.")
        return

    result = recommendations[
        [
            "scheme_name",
            "risk_grade",
            "sharpe_ratio"
        ]
    ]

    print(result.to_string(index=False))


if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDER")
    print("----------------------")

    appetite = input(
        "Enter risk appetite (Low / Moderate / High): "
    )

    recommend_funds(appetite)
