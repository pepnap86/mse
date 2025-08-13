# 📝 Minimal Search Engine in Python

This project implements a **minimal search engine** in Python that indexes local text files using an **inverted index** and **TF-IDF** scoring to rank results.

---

## 📌 Features

- Automatically indexes all `.txt` files inside the `docs/` folder
- Keyword search with relevance ranking using **TF-IDF**
- Generates text snippets showing the context where the search term appears
- Interactive terminal-based execution

---

## 🛠 Requirements

- Python 3.x
- No external libraries required (uses only Python standard modules)

---

## 📂 Project Structure

```
.
├── search_engine.py     # Search engine source code
├── docs/                # Folder with indexed documents (.txt)
└── README.md
```

---

## 🚀 How to Use

1. **Create the documents folder**
   ```bash
   mkdir docs
   ```
   Add some `.txt` files inside `docs/`.

2. **Run the search engine**
   ```bash
   python search_engine.py
   ```

3. **Type a search query**
   - Example:
     ```
     Search: python code
     ```
   - To exit:
     ```
     Search: exit
     ```

---

## ⚙️ How It Works

### 1. Preprocessing
The text is:
- Converted to lowercase
- Tokenized (split into words)
- Stripped of punctuation

### 2. Building the inverted index
A map is created:
```
term -> [(document, frequency), ...]
```

### 3. Calculating IDF
For each term:
```
IDF(term) = log(N / df)
```
where:
- `N` = total number of documents
- `df` = number of documents containing the term

### 4. Search
- The query is tokenized
- The score `TF × IDF` is calculated for each document
- Documents are ranked by relevance

### 5. Snippet
For each matching document, a small text excerpt containing the query term is displayed.

---

## 📈 Example Output

```
Search: python
   ...Python is a popular programming language created by Guido van Rossum...
Search: exit
```

---

## 🔮 Possible Improvements

- Highlight query terms in the snippet
- Implement the **BM25** algorithm for more accurate ranking
- Add stemming and stopword removal
- Web interface using Flask or FastAPI
- Support for Boolean searches (AND/OR)

---

## 📜 License
This project is released under the MIT License.

