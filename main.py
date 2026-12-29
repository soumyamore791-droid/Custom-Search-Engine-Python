
import os
import re
import math
from collections import Counter
from datetime import datetime

FOLDER = "documents"
history = []


def create_documents():
    os.makedirs(FOLDER, exist_ok=True)

    samples = {
        "python.txt": "Python is a programming language. Python is used in AI and data science.",
        "ai.txt": "Artificial intelligence uses machine learning and deep learning.",
        "dbms.txt": "Database management systems store and manage information.",
        "java.txt": "Java is an object oriented programming language.",
        "ml.txt": "Machine learning uses data and algorithms. Python supports machine learning.",
        "web.txt": "Python is used for backend development and web applications."
    }

    for name, content in samples.items():
        path = os.path.join(FOLDER, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


def words(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


def load_documents():
    docs = {}

    for name in os.listdir(FOLDER):
        path = os.path.join(FOLDER, name)

        if os.path.isfile(path) and name.endswith(".txt"):
            with open(path, encoding="utf-8") as f:
                docs[name] = f.read()

    return docs


def score_document(query, content, docs):
    tokens = words(content)
    frequency = Counter(tokens)
    total = max(len(tokens), 1)
    score = 0

    for word in set(words(query)):
        tf = frequency[word] / total

        df = sum(
            word in words(text)
            for text in docs.values()
        )

        idf = math.log((len(docs) + 1) / (df + 1)) + 1
        score += tf * idf

    return score


def search(query):
    docs = load_documents()
    original = query

    if not query.strip():
        print("Enter a search query!")
        return

    # Case sensitivity
    case_match = re.search(r"case:(yes|no)", query, re.I)
    sensitive = case_match and case_match.group(1).lower() == "yes"

    if case_match:
        query = case_match.group(0)
        query = original.replace(case_match.group(0), "")

    # Extract filters
    top = re.search(r"top:(\d+)", query, re.I)
    minimum = re.search(r"minscore:([\d.]+)", query, re.I)
    file_match = re.search(r"file:([\w.-]+)", query, re.I)
    type_match = re.search(r"type:(\w+)", query, re.I)
    title_match = re.search(r"title:([\w.-]+)", query, re.I)
    contains_match = re.search(r"contains:([\w]+)", query, re.I)
    size_match = re.search(r"size:(small|large)", query, re.I)
    before_match = re.search(r"before:(\d{4}-\d{2}-\d{2})", query)
    after_match = re.search(r"after:(\d{4}-\d{2}-\d{2})", query)
    sort_match = re.search(r"sort:(score|name|date)", query, re.I)

    def remove(pattern):
        nonlocal query
        query = re.sub(pattern, "", query, flags=re.I)

    for pattern in [
        r"top:\d+",
        r"minscore:[\d.]+",
        r"file:[\w.-]+",
        r"type:\w+",
        r"title:[\w.-]+",
        r"contains:\w+",
        r"size:(small|large)",
        r"before:\d{4}-\d{2}-\d{2}",
        r"after:\d{4}-\d{2}-\d{2}",
        r"sort:(score|name|date)",
        r"case:(yes|no)"
    ]:
        remove(pattern)

    # Exact phrase
    phrase = None
    match = re.search(r'"([^"]+)"', query)

    if match:
        phrase = match.group(1)
        query = query.replace(match.group(0), "")

    # Boolean operations
    and_mode = bool(re.search(r"\bAND\b", query, re.I))
    or_mode = bool(re.search(r"\bOR\b", query, re.I))
    excluded = re.search(r"\bNOT\s+(\w+)", query, re.I)

    if excluded:
        excluded = excluded.group(1)
    else:
        excluded = None

    query = re.sub(r"\b(AND|OR|NOT)\b", "", query, flags=re.I)

    query_words = set(words(query))
    prefix = re.findall(r"\b(\w+)\*", query)
    query = re.sub(r"\b\w+\*", "", query)

    results = []

    for name, content in docs.items():

        path = os.path.join(FOLDER, name)
        filename = name if not sensitive else name
        text_content = content if sensitive else content.lower()

        if file_match and name.lower() != file_match.group(1).lower():
            continue

        if type_match and not name.lower().endswith("." + type_match.group(1).lower()):
            continue

        if title_match and title_match.group(1).lower() not in name.lower():
            continue

        if contains_match and contains_match.group(1).lower() not in text_content:
            continue

        if phrase and (phrase if sensitive else phrase.lower()) not in text_content:
            continue

        if excluded and excluded.lower() in words(content):
            continue

        if size_match:
            size = os.path.getsize(path)
            if size_match.group(1).lower() == "small" and size > 1024:
                continue
            if size_match.group(1).lower() == "large" and size <= 1024:
                continue

        modified = datetime.fromtimestamp(os.path.getmtime(path)).date()

        try:
            if before_match and modified >= datetime.strptime(before_match.group(1), "%Y-%m-%d").date():
                continue
            if after_match and modified <= datetime.strptime(after_match.group(1), "%Y-%m-%d").date():
                continue
        except ValueError:
            print("Invalid date filter")
            return

        content_words = set(words(content))
        matched = query_words.intersection(content_words)

        if prefix:
            for p in prefix:
                matched.update(
                    word for word in content_words if word.startswith(p)
                )

        if and_mode and query_words and not query_words.issubset(matched):
            continue

        if or_mode and query_words and not matched:
            continue

        if not matched and not phrase and not prefix:
            continue

        relevance = score_document(query, content, docs)

        if minimum and relevance < float(minimum.group(1)):
            continue

        results.append((relevance, name, content))

    sort_type = sort_match.group(1).lower() if sort_match else "score"

    if sort_type == "name":
        results.sort(key=lambda x: x[1].lower())
    elif sort_type == "date":
        results.sort(
            key=lambda x: os.path.getmtime(os.path.join(FOLDER, x[1])),
            reverse=True
        )
    else:
        results.sort(key=lambda x: x[0], reverse=True)

    if top:
        results = results[:int(top.group(1))]

    print("\n========== SEARCH RESULTS ==========")

    if not results:
        print("No results found!")
        return

    for rank, (score, name, content) in enumerate(results, 1):
        print(f"\nRank: {rank}")
        print("File:", name)
        print("Score:", round(score, 4))

        if sensitive:
            query_text = query
        else:
            query_text = query.lower()

        for sentence in re.split(r"[.!?]+", content):
            if (
                phrase and phrase.lower() in sentence.lower()
            ) or any(
                w in words(sentence) for w in words(query_text)
            ):
                print("Match:", sentence.strip())


def statistics():
    docs = load_documents()
    print("\nDOCUMENT STATISTICS")
    print("Total files:", len(docs))

    for name, content in docs.items():
        print(name, "| Words:", len(words(content)))


def count_words(query):
    docs = load_documents()
    keyword = query[6:].strip().lower()

    if not keyword:
        print("Enter a word after count:")
        return

    for name, content in docs.items():
        count = words(content).count(keyword)
        print(f"{name}: {count} occurrences")


def show_help():
    print("""
========= SEARCH COMMANDS =========

python
python AI
"machine learning"
python AND AI
python OR Java
python NOT Java

top:3 python
minscore:0.5 python
file:python.txt
type:txt python
title:python
contains:database
python*
sort:name python
sort:date python
sort:score python
size:small python
size:large python
case:yes Python
case:no python
before:2026-01-01 python
after:2025-01-01 python

count:python
stats
history
help
EXIT
""")


def main():
    create_documents()

    print("\n===== CUSTOM SEARCH ENGINE V3.0 =====")
    show_help()

    while True:
        query = input("\nSearch> ").strip()

        if query.upper() == "EXIT":
            print("Goodbye!")
            break

        elif query.lower() == "help":
            show_help()

        elif query.lower() == "stats":
            statistics()

        elif query.lower() == "history":
            print("Search History:")
            for item in history:
                print("-", item)

        elif query.lower().startswith("count:"):
            count_words(query)

        else:
            history.append(query)

            try:
                search(query)
            except Exception as error:
                print("Error:", error)


if __name__ == "__main__":
    main()
