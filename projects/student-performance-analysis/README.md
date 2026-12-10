# Student Performance Analysis

A beginner-friendly data analytics project that explores fictional student marks and attendance to identify patterns in academic performance.

## Business questions

- What is the average score by subject?
- How does attendance relate to overall marks?
- Which students may benefit from additional academic support?
- How do score distributions vary across subjects?

## Tools

Python, Pandas, Matplotlib

## Run

```bash
python -m pip install -r requirements.txt
python analysis.py --input data/student_performance.csv
```

The script creates cleaned data, subject summaries, an attendance-band summary, and charts in `outputs/`.

## Data note

The included dataset is entirely fictional and must not be interpreted as real student records.

## Limitations

This is descriptive analysis, not a predictive or diagnostic model. Attendance patterns do not establish causation.
