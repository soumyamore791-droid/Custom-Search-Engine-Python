# Custom-Search-Engine-Python
An intermediate-level Custom Search Engine built entirely using Python. It supports keyword searching, phrase matching, Boolean operators (AND, OR, NOT), wildcard searches, filters, sorting, and TF-IDF-based relevance ranking.
# 🔍 Custom Search Engine V3.0

A Python-based Custom Search Engine that allows users to search through local text documents using keywords, Boolean operators, filters, and relevance scoring.

This project is developed using **Python only** and demonstrates concepts of text processing, information retrieval, file handling, and search algorithms.

## 🚀 Features

- **Keyword Search:** Search documents using single or multiple keywords.
- **Boolean Search:** Supports `AND`, `OR`, and `NOT` operators.
- **Exact Phrase Search:** Search for an exact phrase using double quotes.
- **Relevance Ranking:** Ranks search results using TF-IDF-based scoring.
- **Top Results:** Display a limited number of results using `top:N`.
- **Minimum Score:** Filter documents using `minscore`.
- **File Filtering:** Search within a particular file using `file:`.
- **File Type Filtering:** Filter documents by extension using `type:`.
- **Title Search:** Search documents by filename.
- **Content Filtering:** Find files containing specific text.
- **Wildcard Search:** Search words using prefix matching (`python*`).
- **Case Sensitivity:** Supports case-sensitive and case-insensitive searches.
- **Sorting:** Sort results by score, filename, or modification date.
- **File Size Filtering:** Filter small and large files.
- **Date Filtering:** Search files modified before or after a specific date.
- **Word Counter:** Count keyword occurrences in documents.
- **Search History:** View previously searched queries.
- **Document Statistics:** Display the total number of documents and word counts.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| OS Module | File and directory management |
| RE Module | Text processing and pattern matching |
| Math Module | Relevance score calculation |
| Collections (Counter) | Word frequency counting |
| Datetime Module | File date filtering |

## 📂 Project Structure

```text
Custom-Search-Engine/
│
├── documents/
│   ├── python.txt
│   ├── ai.txt
│   ├── dbms.txt
│   ├── java.txt
│   ├── ml.txt
│   └── web.txt
│
├── main.py
│
└── README.md
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open Project Folder

```bash
cd Custom-Search-Engine
```

### Step 3: Run the Project

```bash
python main.py
```

**Note:** Python 3 is required. No external Python libraries are needed.

## 💻 How to Use

After running the program, the search interface will appear:

```text
===== CUSTOM SEARCH ENGINE V3.0 =====

Search>
```

Enter your search query and explore the available commands.

## 🔎 Search Commands & Examples

### 1. Basic Search

```text
python
python AI
machine learning
```

### 2. Boolean Search

```text
python AND AI
python OR Java
python NOT Java
```

### 3. Exact Phrase Search

```text
"machine learning"
"programming language"
```

### 4. Advanced Search Filters

| Command | Example | Description |
|---|---|---|
| Top results | `top:3 python` | Show top 3 results |
| Minimum score | `minscore:0.5 python` | Filter by relevance score |
| File filter | `file:python.txt` | Search a specific file |
| Type filter | `type:txt python` | Search by file extension |
| Title filter | `title:python` | Match filename |
| Content filter | `contains:database` | Match content |
| Wildcard | `python*` | Match words starting with python |
| Case sensitive | `case:yes Python` | Case-sensitive search |
| Case insensitive | `case:no python` | Case-insensitive search |
| Sort by name | `sort:name python` | Alphabetical sorting |
| Sort by date | `sort:date python` | Latest modified first |
| Sort by score | `sort:score python` | Relevance sorting |
| Small files | `size:small python` | Files up to 1 KB |
| Large files | `size:large python` | Files above 1 KB |

### 5. Date-Based Search

```text
before:2026-01-01 python
after:2025-01-01 python
```

### 6. Additional Commands

```text
count:python
stats
history
help
EXIT
```

## 🧠 How It Works

The Custom Search Engine follows these steps:

1. **Document Creation:** Creates a documents folder with sample text files.
2. **Document Loading:** Reads all available `.txt` files.
3. **Query Processing:** Processes the user's search query.
4. **Tokenization:** Converts text into individual words.
5. **Filtering:** Applies Boolean operators and search filters.
6. **Relevance Calculation:** Calculates document relevance using TF-IDF-inspired scoring.
7. **Ranking:** Sorts documents according to relevance scores.
8. **Result Display:** Displays matching filenames, scores, and relevant sentences.

## 📊 Relevance Scoring

The project uses a TF-IDF-inspired formula:

**TF (Term Frequency):**

Measures how frequently a search word appears in a document.

**IDF (Inverse Document Frequency):**

Measures how rare a word is across all documents.

The final score is calculated as:

```text
TF = Word Frequency / Total Words

IDF = log((Total Documents + 1) /
          (Documents Containing Word + 1)) + 1

Score = Sum of (TF × IDF)
```

Documents with higher relevance scores are displayed first.

## 🎯 Learning Outcomes

Through this project, I explored:

- Python file handling and directory management.
- Regular expressions and text processing.
- Data structures such as dictionaries and sets.
- Word frequency analysis.
- Information retrieval concepts.
- TF-IDF-based relevance scoring.
- Boolean search operations.
- Building an interactive command-line application.

## 🔮 Future Improvements

- Support for PDF and DOCX document searching.
- Advanced ranking algorithms such as BM25.
- Search suggestions and autocomplete.
- Highlighting matching keywords.
- Search inside nested folders.
- Improved query parsing and validation.
- Web-based search interface.
- Database integration.

## 👨‍💻 Author

**Soumya More**

B.Tech Computer Science Engineering | AI & ML

Interested in Python, Artificial Intelligence, Machine Learning, and Software Development.

---

⭐ **If you find this project interesting, consider giving it a star!**

