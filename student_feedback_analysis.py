"""
Student Feedback Survey Analysis
================================
Capstone Project - Programming for Problem Solving Using Python (CSE 101)
Team ID: T06 | Divyanshu Mishra (Roll No. 2601730166) | B.Tech CSE, Semester 1
K.R. Mangalam University, Gurugram

The program reads a Google Form survey exported as CSV, cleans the data,
converts word ratings (Excellent ... Poor) into numbers (5 ... 1), and finds:
  * average rating per question and per course
  * response counts by course and by improvement category
  * the top three improvement suggestions
It draws labelled charts with Matplotlib and saves a findings summary.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # so charts are saved as files on any machine
import matplotlib.pyplot as plt

DATA_FILE = "student_feedback_survey.csv"
CHART_DIR = "charts"

# Dictionary that converts word ratings into numbers
RATING_MAP = {"excellent": 5, "very good": 4, "good": 3, "average": 2, "poor": 1}

QUESTION_COLUMNS = ["Teaching Quality", "Course Content Quality", "Pace of Teaching",
                    "Doubt Clearing and Support", "Lab and Practical Sessions",
                    "Overall Satisfaction"]
COURSE_COLUMN = "Course"
CATEGORY_COLUMN = "What needs improvement the most?"
SUGGESTION_COLUMN = "Your suggestion for improvement"


def load_survey(file_name):
    """Read the survey CSV file. Returns a DataFrame or None on error."""
    try:
        data = pd.read_csv(file_name)
        print(f"Loaded '{file_name}' with {len(data)} raw responses.")
        return data
    except FileNotFoundError:
        print(f"ERROR: File '{file_name}' not found. Keep it in the same folder as this program.")
    except pd.errors.ParserError:
        print(f"ERROR: '{file_name}' is not a valid CSV file.")
    except Exception as error:  # any other reading problem
        print("ERROR while reading the file:", error)
    return None


def rating_to_number(value):
    """Convert one word rating (e.g. 'Very Good') to a number (4)."""
    try:
        return RATING_MAP[str(value).strip().lower()]
    except KeyError:
        return np.nan  # blank or unknown rating becomes NaN and is dropped later


def clean_data(data):
    """Remove duplicate and incomplete rows and convert ratings to numbers."""
    data = data.drop_duplicates()                      # duplicate form submissions
    data = data.dropna(subset=[COURSE_COLUMN])         # rows with no course selected
    for column in QUESTION_COLUMNS:
        data[column] = data[column].apply(rating_to_number)
    data = data.dropna(subset=QUESTION_COLUMNS)        # rows with blank ratings
    print(f"After cleaning: {len(data)} valid responses.")
    return data


def average_per_question(data):
    """Average rating of every survey question (dictionary)."""
    averages = {}
    for column in QUESTION_COLUMNS:
        averages[column] = round(float(data[column].mean()), 2)
    return averages


def average_per_course(data):
    """Average of all question ratings for every course (dictionary)."""
    averages = {}
    for course, group in data.groupby(COURSE_COLUMN):
        averages[course] = round(float(group[QUESTION_COLUMNS].mean().mean()), 2)
    return averages


def count_by_category(data, column):
    """Count responses for each value of a column (dictionary)."""
    counts = {}
    for value, group in data.groupby(column):
        counts[value] = len(group)
    return counts


def top_suggestions(data, top_n=3):
    """Top improvement categories with one real student suggestion each."""
    counts = count_by_category(data, CATEGORY_COLUMN)
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    result = []
    for category, count in ranked[:top_n]:
        example = data[data[CATEGORY_COLUMN] == category][SUGGESTION_COLUMN].iloc[0]
        result.append((category, count, example))
    return result


def make_charts(data, question_avg, course_avg, category_counts):
    """Draw and save four labelled charts in the charts folder."""
    os.makedirs(CHART_DIR, exist_ok=True)

    # Chart 1 - Bar chart: average rating per question
    plt.figure(figsize=(9, 5))
    plt.bar(list(question_avg.keys()), list(question_avg.values()),
            color="#4f46e5", edgecolor="black")
    plt.title("Average Rating per Question")
    plt.xlabel("Survey Question")
    plt.ylabel("Average Rating (out of 5)")
    plt.ylim(0, 5)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/chart1_avg_rating_per_question.png", dpi=150)
    plt.close()

    # Chart 2 - Bar chart: average rating per course
    plt.figure(figsize=(9, 5))
    plt.bar(list(course_avg.keys()), list(course_avg.values()),
            color="#0891b2", edgecolor="black")
    plt.title("Average Rating per Course")
    plt.xlabel("Course")
    plt.ylabel("Average Rating (out of 5)")
    plt.ylim(0, 5)
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/chart2_avg_rating_per_course.png", dpi=150)
    plt.close()

    # Chart 3 - Pie chart: share of responses by course
    course_counts = count_by_category(data, COURSE_COLUMN)
    plt.figure(figsize=(8, 6))
    plt.pie(list(course_counts.values()), autopct="%1.1f%%", startangle=90)
    plt.legend(list(course_counts.keys()), loc="center left",
               bbox_to_anchor=(0.92, 0.5), fontsize=8)
    plt.title("Share of Responses by Course")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/chart3_responses_by_course_pie.png", dpi=150)
    plt.close()

    # Chart 4 - Bar chart: what students want improved
    plt.figure(figsize=(9, 5))
    plt.barh(list(category_counts.keys()), list(category_counts.values()),
             color="#f59e0b", edgecolor="black")
    plt.title("Responses by Improvement Category")
    plt.xlabel("Number of Responses")
    plt.ylabel("Improvement Category")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/chart4_improvement_categories.png", dpi=150)
    plt.close()
    print(f"4 charts saved in the '{CHART_DIR}' folder.")


def save_summary(total, question_avg, course_avg, category_counts, top3):
    """Write the main findings to a text file and the cleaned data to a CSV."""
    lines = ["STUDENT FEEDBACK SURVEY ANALYSIS - FINDINGS SUMMARY",
             "=" * 52,
             f"Total valid responses analysed: {total}", "",
             "Average rating per question (out of 5):"]
    for question, value in question_avg.items():
        lines.append(f"  {question}: {value}")
    lines.append("\nAverage rating per course (out of 5):")
    for course, value in course_avg.items():
        lines.append(f"  {course}: {value}")
    lines.append("\nResponses by improvement category:")
    for category, count in sorted(category_counts.items(),
                                  key=lambda item: item[1], reverse=True):
        lines.append(f"  {category}: {count}")
    lines.append("\nTop 3 improvement suggestions:")
    for rank, (category, count, example) in enumerate(top3, start=1):
        lines.append(f"  {rank}. {category} ({count} students) - e.g. \"{example}\"")
    with open("findings_summary.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines))
    print("Findings written to 'findings_summary.txt'.")


def main():
    data = load_survey(DATA_FILE)
    if data is None:
        return
    data = clean_data(data)
    data.to_csv("cleaned_feedback_data.csv", index=False)   # file writing
    print("Cleaned data written to 'cleaned_feedback_data.csv'.")

    question_avg = average_per_question(data)
    course_avg = average_per_course(data)
    category_counts = count_by_category(data, CATEGORY_COLUMN)
    top3 = top_suggestions(data)

    print("\nAverage rating per question:")
    for question, value in question_avg.items():
        print(f"  {question}: {value} / 5")
    print("\nAverage rating per course:")
    for course, value in course_avg.items():
        print(f"  {course}: {value} / 5")
    print("\nTop 3 improvement suggestions:")
    for rank, (category, count, example) in enumerate(top3, start=1):
        print(f"  {rank}. {category} ({count} students) - e.g. \"{example}\"")

    make_charts(data, question_avg, course_avg, category_counts)
    save_summary(len(data), question_avg, course_avg, category_counts, top3)


if __name__ == "__main__":
    main()
