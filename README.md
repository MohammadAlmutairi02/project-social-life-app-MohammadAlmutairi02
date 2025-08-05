# Social Life App - Course Project

## Project Description

This project is a "social life app" designed to help users manage their schedules, events, and community interactions. The system is built in two parts: a native desktop application and a comprehensive web application. Both applications will follow the CRUD (Create, Read, Update, Delete) convention for managing data.

The development process will follow Agile methodologies, with progress delivered in sprints.The primary goal is to practice the full Software Development Life Cycle (SDLC) from requirements gathering to deployment and documentation.

### Technology Stack

* **Desktop Application:** Python 3.x with the Tkinter library.
* **Web Application (Backend API):** Java with the Spring Boot framework.
* **Version Control:** Git & GitHub.

### Desktop App Environment Setup

These instructions are for setting up and running the Python Tkinter desktop application.

1.  **Clone the repository:**
    ```bash
    git clone git@github.com:MohammadAlmutairi02/project-social-life-app-MohammadAlmutairi02.git
    cd project-social-life-app-MohammadAlmutairi02
    ```

2.  **Run the application:**
    ```bash
    python3 main.py
    ```

---

## Agile Planning (Sprint 1) 

### Sprint 1 Goal:
* Establish the core project structure for the Desktop App, implement user authentication (login/logout), and create the main application window with a basic navigation menu.

### Sprint 1 Backlog:

**User Story 1: User Authentication**
* **As a user, I want to log in to the application so that I can access my personal information.**
    * **Task 1.1:** Design the UI for the login window using Tkinter.
    * **Task 1.2:** Create the main application window, which is initially hidden.
    * **Task 1.3:** Implement logic to validate user credentials (initially with hardcoded values).
    * **Task 1.4:** On successful login, hide the login window and show the main application window.

**User Story 2: Main Application Interface**
* **As a user, I want to see a main window with clear navigation after I log in.**
    * **Task 2.1:** Create a top menu bar in the main window (e.g., File, Edit, View Schedule).
    * **Task 2.2:** Create a main frame/canvas area where different views (like the schedule) will be displayed.
    * **Task 2.3:** Implement a "Logout" option in the "File" menu that closes the main window and shows the login screen again.

**User Story 3: Project Setup**
* **As a developer, I want the basic project structure and dependencies defined.**
    * **Task 3.1:** Set up the Git repository with a `.gitignore` file suitable for Python.
    * **Task 3.2:** Create the initial file structure (`main.py`, `ui/`, `services/`).
    * **Task 3.3:** Create the `requirements.txt` file.