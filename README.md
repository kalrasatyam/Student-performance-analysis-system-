# Student Performance Analysis System

A Python-based console application to manage and analyse student academic performance across multiple subjects.

## Features

- **Add Students** – enter roll number, name, and marks in 5 subjects (Maths, Physics, Chemistry, English, Programming)
- **View All Students** – tabular display with average and grade
- **Subject Averages** – class-wide average for each subject
- **Top & Lowest Performers** – identify the highest and lowest scoring students
- **Weak Subjects** – flag subjects with a class average below 60
- **Student Summary** – individual pass/fail breakdown with grade
- **Class Summary** – overall class statistics
- **Persistent Storage** – save and load data from `students.csv`

## Grading Scale

| Average | Grade |
|---------|-------|
| ≥ 90    | A     |
| ≥ 75    | B     |
| ≥ 60    | C     |
| ≥ 40    | D     |
| < 40    | F     |

## How to Run

```bash
python main.py
```

## Project Structure

```
├── main.py               # main application code
├── students.csv          # sample / saved student data
├── README.md             # this file
└── docs/
    └── project_report.docx   # detailed project report
```

## Course

Computational Thinking and Programming (2026CSAE100)
