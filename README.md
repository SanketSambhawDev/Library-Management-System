<h1 align="center">📚 Library Management System</h1>

<p align="center">
  <img src="assets/library-management-animation.gif" width="650">
</p>

<h3 align="center">
  A Python-based Library Management System
</h3>


---

## 🚀 About the Project

The Library Management System is a command-line application built using Python. It helps manage books, library members, book issuing and returning, and library records.

The project uses CSV files for data storage and a modular structure to keep the code organized and maintainable.

## ✨ Features

- 📚 **Book Management** – Add and view books.
- 👥 **Member Management** – Register members and view member records.
- 📤 **Issue Books** – Issue available books to registered members.
- 📥 **Return Books** – Return books and update availability.
- 🔍 **Search Books** – Search by Book ID, title, or author.
- 📊 **Library Reports** – View total titles, physical copies, available copies, issued copies, and registered members.
- 🆔 **Automatic ID Generation** – Generate unique IDs for books, members, and transactions.
- 🛡️ **Duplicate Prevention** – Prevent duplicate email addresses and phone numbers.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| CSV | Data storage |
| OS module | File existence checking |
| Datetime | Issue and return dates |
| Functions | Reusable code |
| Modules | Organized project structure |

## 📂 Project Structure

```text
Library-Management-System/
│
├── assets/
│   └── coding-animation.gif
│
├── books.py
├── members.py
├── menu.py
├── transactions.py
├── search.py
├── reports.py
├── .gitignore
└── README.md
```

## ⚙️ Installation & Usage

**1. Clone this repository**

```bash
git clone https://github.com/SanketSambhawDev/Library-Management-System.git
```

**2. Open the project directory**

```bash
cd Library-Management-System
```

**3. Run the application**

```bash
python menu.py
```

No external Python packages are required.

## 🗃️ Data Storage

The application uses three CSV files:

- `books.csv` – Stores book details and copy availability.
- `members.csv` – Stores registered member information.
- `transactions.csv` – Stores book issue and return records.

These files are maintained locally and excluded from GitHub using `.gitignore`.

## 🧠 Python Concepts Practiced

- Functions and modular programming
- Lists and loops
- Conditional statements
- CSV reading and writing
- File handling
- OS module
- Date and time handling
- Searching and data validation
- Working with multiple Python modules

## 🔮 Future Improvements

- Object-Oriented Programming (OOP)
- SQL database integration
- Graphical user interface
- Fine calculation for late returns
- Member authentication
- Web-based library management system

---

## 👨‍💻 Author

**Sanket Sambhaw**

GitHub: [@SanketSambhawDev](https://github.com/SanketSambhawDev)

<p align="center">
  ⭐ If you like this project, consider giving it a star!
</p>
