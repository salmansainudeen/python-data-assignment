# Python data assignment

Written answers for all three assignments: [answers.md](answers.md)

Q1 to Q3 from Problem Statement 1.

Install what's needed:

```
pip install -r requirements.txt
```

## Q1 - books API to SQLite

```
python q1_books_api_to_sqlite.py
```

Gets 10 books for "python" from the Open Library API, saves them in books.db and prints them. Running it again won't add the same books twice.

## Q2 - student scores and bar chart

There's no public API for student scores, so I serve a JSON file locally:

```
cd data
python -m http.server 8000
```

Then in another terminal:

```
python q2_student_scores_chart.py
```

Prints the average and saves the chart as student_scores.png.

## Q3 - CSV to SQLite

```
python q3_csv_to_sqlite.py
```

Reads data/users.csv, skips bad emails and saves the rest in users.db.
