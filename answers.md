# Salman Sainudeen - Technical Assignment Responses

## Assignment 1: Python and SQLite

All three are in my GitHub repo: [github.com/salmansainudeen/python-data-assignment](https://github.com/salmansainudeen/python-data-assignment). The README explains how to run each one.

### Q1: Fetching books from an API and storing them in SQLite

I used the Open Library search API. I first printed one result to see which fields I needed: `title`, `author_name` (a list, so I take the first name) and `first_publish_year`. Then I loop through the first 10 results, save them in a `books` table in SQLite using `?` placeholders, and read everything back.

```python
url = "https://openlibrary.org/search.json?q=python"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

books = []
for doc in data["docs"][:10]:
    title = doc.get("title")
    author = doc.get("author_name", ["Unknown"])[0]
    year = doc.get("first_publish_year")
    books.append((title, author, year))

cur.executemany("INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)", books)
```

The table has `UNIQUE(title, author)`, so with `OR IGNORE` running it again doesn't add the same books twice.

Running it prints the status code, the first raw result, and then the 10 rows read back from the database.

### Q2: Student scores, the average and a bar chart

There's no public API with student scores that I could find, so I made a small `students.json` file and served it locally with `python -m http.server`. That way the script still gets its data over HTTP, like a real API. It splits the names and scores into two lists, works out the average with `sum() / len()`, and draws a bar chart with a red dashed line at the average.

```text
Average score: 76.17
Highest: 95 Lowest: 57
Chart saved as student_scores.png
```

### Q3: Importing users from a CSV into SQLite

The script reads the CSV with `csv.DictReader`, skips any row where the email has no @ in it, and inserts the rest with `?` placeholders. I made the email column `UNIQUE` and used `INSERT OR IGNORE`, so running it again doesn't add the same users twice.

```text
Skipping bad email: arjun.das.example.com
(1, 'Aisha Khan', 'aisha.khan@example.com')
(2, 'Rahul Menon', 'rahul.menon@example.com')
(3, 'Meera Nair', 'meera.nair@example.com')
(4, 'Fatima Rashid', 'fatima.rashid@example.com')
```

### Q4: The most complex Python code I've written

[github.com/salmansainudeen/ioc-checker](https://github.com/salmansainudeen/ioc-checker). It takes a list of IPs, domains and file hashes, checks them against AbuseIPDB and VirusTotal, and writes a CSV with a verdict that can go straight into a SOC ticket. The tricky part was VirusTotal's free tier only allowing 4 lookups a minute, so I had to pace the requests. I also had to clean up defanged IOCs like `evil[.]com` and skip private IPs that would just waste API calls. It has 16 offline unit tests.

### Q5: The most complex database code I've written

Most of my work so far has been in security rather than databases, so my best database code is Q1 and Q3 in the repo above ([github.com/salmansainudeen/python-data-assignment](https://github.com/salmansainudeen/python-data-assignment)).

## Assignment 2: LLMs, chatbots and vector databases

### Self-rating

LLM: B, AI: B, Machine Learning: C, Deep Learning: C

I've written code that calls LLM APIs, but I haven't built anything production-ready on my own, so B fits for LLM and AI. For ML and deep learning I understand the ideas but haven't trained models myself, so those are C.

### How I'd build an LLM chatbot

I'd start by deciding what the bot should answer and what it should refuse. Then I'd take the documents it needs, split them into small chunks, turn each chunk into an embedding and store them in a vector database. When someone asks a question, the question gets embedded too, the closest chunks are pulled out, and they go to the LLM with an instruction to answer only from them. I'd keep the last few messages so the conversation has context, and add checks for prompt injection and for answers that aren't backed by the documents. Before going live I'd test it on a list of questions with known answers, and keep logging bad answers afterwards so I can fix them.

### Vector databases

A vector database stores text as embeddings, lists of numbers that capture what the text means, and finds the entries closest to a question. That's how it can match "laptop won't boot" with "computer fails to start" even though the words are different, which a normal SQL search can't do.

My example: a SOC wants analysts to search years of old incident tickets in plain English, and the data can't leave the company. I'd pick Qdrant, because it's open source and runs on our own servers, and it can filter results (by customer, for example) so analysts only see tickets they're allowed to see. If the tickets were already in PostgreSQL, pgvector would be the simpler choice.

## Assignment 3: A project I'm proud of

**My home detection lab with Wazuh and Sysmon: [github.com/salmansainudeen/detection-lab](https://github.com/salmansainudeen/detection-lab)**

The first problem was that the dashboard showed nothing at all. It took a lot of digging to find out the Windows clock was 5.5 hours off, so every event looked like it came from the future.

Once events were coming in, a level 15 alert (rule 92213) kept firing on PowerShell's own execution-policy test file. I wrote a tuning rule (100110) that only silences that exact file, so anything else dropped into Temp still alerts.

The one I learned the most from was a level 12 alert for `sdbinst.exe`. Command lines weren't being logged, so I couldn't just look at what ran. I had to go through the registry by hand to prove it was benign, and after that I turned on command-line logging.
