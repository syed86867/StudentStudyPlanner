# Student Study & Revision Planner

A Python-based application designed to help students organise their study sessions, manage revision tasks, track study hours, and monitor their learning progress.

The application provides two interfaces: a Command-Line Interface (CLI) and a Graphical User Interface (GUI) built with Tkinter.

## Features

- **Add Study Sessions:** Add subjects, topics, study hours, and completion status.
- **View Sessions:** Display all saved study sessions.
- **Search Sessions:** Search sessions by subject or topic.
- **Sort Sessions:** Organise sessions by subject, hours, or status.
- **Edit Sessions:** Update existing study session details.
- **Delete Sessions:** Remove unwanted study sessions.
- **Study Summary:** View total, completed, and remaining study hours.
- **Subject Summary:** View study hours grouped by subject.
- **Data Persistence:** Store and reload study data using JSON files.
- **CLI and GUI:** Use either the command-line interface or the Tkinter graphical interface.

## Technologies Used

- Python 3
- Tkinter
- JSON
- Git
- GitHub

## Project Structure

```text
StudentStudyPlanner/
│
├── source_code/
│   ├── core.py
│   ├── cli.py
│   ├── gui.py
│   └── study_data.json
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/syed86867/StudentStudyPlanner.git
```

### 2. Navigate to the Project Directory

```bash
cd StudentStudyPlanner
```

### 3. Run the Application

**Command-Line Interface (CLI):**

```bash
cd source_code
python cli.py
```

**Graphical User Interface (GUI):**

```bash
python gui.py
```

Python 3 must be installed on your system. Tkinter is included with many standard Python installations.

## Data Storage

The application uses JSON for local data storage.

- Study sessions are stored in `study_data.json`.
- Data is loaded when the core module starts.
- Changes can be saved and reloaded.
- The application does not require an online database or internet connection to manage study sessions.

## Application Interfaces

The project supports two ways of interacting with the study planner:

- **CLI:** A menu-driven interface for managing study sessions through terminal commands.
- **GUI:** A graphical interface with input fields, buttons, and a table for managing study records.

## GenAI Acknowledgement

Microsoft ChatGPT (OpenAI) was used as a GenAI-assisted reviewer to review code and provide feedback on potential improvements. The project implementation and code were developed by the student.

## Author

**Syed Ashir Ali**

GitHub: [@syed86867](https://github.com/syed86867)
