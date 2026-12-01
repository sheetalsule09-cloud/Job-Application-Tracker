# Job Application Tracker

A beginner-friendly Python + SQLite command-line project to organize and track job applications.

## Features

- Add job applications with company, role, location, date, status, and notes
- View all saved applications
- Search applications by company name
- Update application status
- Delete an application after confirmation
- View a summary of applications by status
- Store data persistently in a local SQLite database

## Tech stack

- **Python 3**
- **SQLite** (using Python's built-in `sqlite3` module)

No third-party packages are required.

## Project structure

```text
Job_Application_Tracker/
├── main.py          # Command-line menu and user interaction
├── database.py      # SQLite database and CRUD operations
├── README.md        # Project documentation
├── requirements.txt # Dependencies
└── .gitignore       # Files excluded from Git
```

## Run locally

1. Install Python 3.10 or later.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run:

   ```bash
   python main.py
   ```

The `jobs.db` database file is created automatically the first time the program runs.

## Application statuses

- Applied
- Interview
- Selected
- Rejected
- On Hold

## Concepts demonstrated

- Variables, input, output, loops, and conditional statements
- Functions and modular programming
- Exception handling and input validation
- SQLite database connectivity
- SQL `CREATE`, `INSERT`, `SELECT`, `UPDATE`, and `DELETE`
- Parameterized SQL queries to help prevent SQL injection
- Basic reporting with aggregate queries (`COUNT` and `GROUP BY`)

## Example workflow

1. Select **Add application**.
2. Enter the company, role, location, and application date.
3. Select a status and optionally add notes.
4. Use **View all applications** to see saved records.
5. Update a status when the application progresses.

## Future improvements

- Build a web interface using Flask
- Add reminders and interview dates
- Export application data to CSV or Excel
- Add charts showing application progress
- Add user login and authentication

## Author

Add your name and GitHub profile here.
