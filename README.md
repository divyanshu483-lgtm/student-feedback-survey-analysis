# Student Feedback Survey Analysis

Capstone Project - Programming for Problem Solving Using Python (CSE 101)
Team ID: T06 | Divyanshu Mishra (Roll No. 2601730166) | B.Tech CSE, Semester 1
K.R. Mangalam University, Gurugram | Supervisor: Dr. Ravinder Beniwal

## About
A Python program that analyses student feedback survey responses collected
through a Google Form (exported as CSV). It cleans the data, converts word
ratings (Excellent ... Poor) into numbers (5 ... 1), calculates average
ratings per question and per course, counts responses by category, draws
labelled charts and lists the top three improvement suggestions.

## Files
- `student_feedback_analysis.py` - the complete program
- `student_feedback_survey.csv` - the survey dataset (49 responses)
- `cleaned_feedback_data.csv` - cleaned data produced by the program (47 valid responses)
- `findings_summary.txt` - findings written by the program
- `charts/` - the four charts produced by the program
- `Student_Feedback_Survey_Analysis_Report.pdf` - the project report

## How to run
1. Install the libraries: `pip install pandas numpy matplotlib`
2. Keep `student_feedback_survey.csv` in the same folder as the program.
3. Run: `python student_feedback_analysis.py`
4. See the results on the screen, in the `charts/` folder and in
   `findings_summary.txt`.

## Main findings
- Highest rated area: Teaching Quality (3.89 / 5)
- Lowest rated area: Pace of Teaching (3.13 / 5)
- Top improvements asked by students: more practical sessions, slower
  teaching pace, better study material.

## Project Report
The complete project report (28 pages, in the university's sample format) is
available on Google Drive:
https://drive.google.com/file/d/1c48iN6cIPP1TWvAV_37s4T31ma5Zx54X/view?usp=sharing
