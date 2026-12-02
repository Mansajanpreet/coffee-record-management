# Coffee Record Management

A beginner Python project based on first-semester file-handling coursework at Kristianstad University. The original coursework scripts were organized into a menu-driven application with AI-assisted improvements.

## Features
- Add coffee descriptions and quantities (in pounds).
- Search for records by exact description.
- Update quantities and delete matching records.
- Store inventory in a local text file.

## Run locally
Requires Python 3; no external packages. Open a terminal in this folder and run:

```bash
python main.py
```

Choose an option from the menu. Add a record before searching. Each record occupies two lines in `coffee.txt`: description and quantity. Use unique descriptions to avoid updating or deleting multiple matching records.

## Concepts practiced
Functions, loops, conditional statements, text files, Boolean flags, temporary files and basic exception handling.

## Limitations
This is a learning project, not a production inventory system. Searches are case-sensitive; input validation is basic. Data is stored locally, not in a database.

## Acknowledgements
Based on university coursework exercises. Credit belongs to the original course or textbook authors where applicable.
