import csv
from pathlib import Path

FILE_PATH = "data/feedback.csv"

def save_feedback(feature, style, feedback):
    print(feature, style, feedback)

    Path("data").mkdir(exist_ok=True)

    file_exists = Path(FILE_PATH).exists()

    with open(FILE_PATH, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Feature",
                "PromptStyle",
                "Feedback"
            ])

        writer.writerow([
            feature,
            style,
            feedback
        ])