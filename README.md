# PlaceMux Feature Scope & Profiling

## Problem Statement

Predict whether a student will be hired based on skill scores and attendance.

## Target Variable

target_hired

0 = Not Hired

1 = Hired

## Success Metric

- Accuracy
- F1 Score

## Candidate Features

- Python Score
- SQL Score
- Communication Score
- Attendance

## Leakage Check

student_id removed because it has no predictive value.

## Class Balance

Balanced dataset with hired and non-hired students.

## Modelling Approach

Binary Classification

## Repository Structure

- README.md
- feature_profile.py
- student_data.csv
