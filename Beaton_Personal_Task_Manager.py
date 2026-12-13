#I did basic level
#Terminal Results
#Run 1 - no tasks.db file existed yet:
#   Task added with ID: 1
#   Task added with ID: 2
#   Task added with ID: 3
#   Task added with ID: 4
#   Task added with ID: 5
#   Task added with ID: 6
#
#   === All Tasks ===
#   ID   Title                      Priority   Status       Due Date
#   ---  -------------------------  ---------  -----------  ----------
#   1    Submit Python assignment   High       Pending      2026-12-15
#   2    Study for finals           High       Pending      2026-12-18
#   3    Call mom on her birthday   High       Pending      2026-12-20
#   6    Return library books       Low        Pending      2026-12-19
#   4    Complete week 7 forum dis  Medium     Pending      2026-12-14
#   5    Pay internet bill          Medium     Pending      2026-12-17
#
#   === Pending Tasks ===
#   ID   Title                      Priority   Status       Due Date
#   ---  -------------------------  ---------  -----------  ----------
#   1    Submit Python assignment   High       Pending      2026-12-15
#   2    Study for finals           High       Pending      2026-12-18
#   3    Call mom on her birthday   High       Pending      2026-12-20
#   6    Return library books       Low        Pending      2026-12-19
#   4    Complete week 7 forum dis  Medium     Pending      2026-12-14
#   5    Pay internet bill          Medium     Pending      2026-12-17
#
#   Status updated for task 2: True
#   Task 6 deleted: True
#
#   === All Tasks ===
#   ID   Title                      Priority   Status       Due Date
#   ---  -------------------------  ---------  -----------  ----------
#   1    Submit Python assignment   High       Pending      2026-12-15
#   2    Study for finals           High       In Progress  2026-12-18
#   3    Call mom on her birthday   High       Pending      2026-12-20
#   4    Complete week 7 forum dis  Medium     Pending      2026-12-14
#   5    Pay internet bill          Medium     Pending      2026-12-17
#
#Note: ORDER BY priority sorts the words alphabetically, so High comes
#first, then Low, then Medium. Titles longer than 25 characters are cut
#short with slicing ("Submit Python assignment week 7" and
#"Complete week 7 forum discussion").
#
#Test Cases
#1 First run, no .db file: tasks.db was created automatically, the table
#   was created without error, and the tasks got IDs 1 to 6 in order.
#2 Second run without deleting tasks.db: the new tasks got IDs 7 to 12
#   (AUTOINCREMENT carried on), and the Run 1 tasks were still there,
#   including task 2 "In Progress".
#3 update_task_status() on a valid ID (2): returned True, and task 2 showed
#   "In Progress" in the next display.
#4 update_task_status() on a missing ID (999): returned False, nothing
#   changed, no crash.
#5 delete_task() on a valid ID (6): returned True, and task 6 no longer
#   appears in get_all_tasks().
#6 get_tasks_by_status("Done") with no Done tasks: returned [] and
#   display_tasks() printed "No tasks found."
# -----------------------------------------------------------------------

import sqlite3


#Function 1: open (or create) the database file and return the connection
def create_connection(db_file):
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as error:
        print(f"Could not connect to the database '{db_file}': {error}")
        return None


#Function 2: create the tasks table if it does not exist yet
def setup_database(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT    NOT NULL,
                description TEXT,
                priority    TEXT    DEFAULT 'Medium',
                status      TEXT    DEFAULT 'Pending',
                due_date    TEXT,
                project_id  INTEGER
            )
        """)
    except sqlite3.Error as error:
        print(f"Could not create the tasks table: {error}")


#Function 3: add one task and return its new id (None if it fails)
def add_task(conn, title, description, priority, due_date):
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description, priority, due_date, project_id) VALUES (?, ?, ?, ?, ?)",
            (title, description, priority, due_date, None)
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.Error as error:
        print(f"Could not add the task: {error}")
        return None


#Function 4: return every task, ordered by priority and then due date
def get_all_tasks(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks ORDER BY priority, due_date")
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Could not read the tasks: {error}")
        return []


#Function 5: return the tasks that have the given status, ordered by priority
def get_tasks_by_status(conn, status):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE status = ? ORDER BY priority", (status,))
        return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Could not read the tasks: {error}")
        return []


#Function 6: change one task's status; return True if a row was changed
def update_task_status(conn, task_id, new_status):
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, task_id))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Could not update the task: {error}")
        return False


#Function 7: delete one task; return True if a row was deleted
def delete_task(conn, task_id):
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as error:
        print(f"Could not delete the task: {error}")
        return False


#Function 8: print a list of task rows as an aligned table
def display_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks found.")
        return
    print(f"{'ID':<5}{'Title':<27}{'Priority':<11}{'Status':<13}{'Due Date'}")
    print(f"{'---':<5}{'-' * 25:<27}{'-' * 9:<11}{'-' * 11:<13}{'-' * 10}")
    for task in tasks:
        #each row is (id, title, description, priority, status, due_date, project_id)
        short_title = task[1][:25]
        print(f"{task[0]:<5}{short_title:<27}{task[3]:<11}{task[4]:<13}{task[5]}")


#Main program

#Step 1: connect to the database
conn = create_connection("tasks.db")
if conn is None:
    print("The program cannot continue without a database connection.")
else:
    #Step 2: make sure the tasks table exists
    setup_database(conn)

    #Step 3: add six tasks and print each new id
    assignment_id = add_task(conn, "Submit Python assignment week 7", "Upload the finished program and test results", "High", "2026-12-15")
    print(f"Task added with ID: {assignment_id}")
    finals_id = add_task(conn, "Study for finals", "Review notes for every course", "High", "2026-12-18")
    print(f"Task added with ID: {finals_id}")
    birthday_id = add_task(conn, "Call mom on her birthday", "Wish her a happy birthday", "High", "2026-12-20")
    print(f"Task added with ID: {birthday_id}")
    forum_id = add_task(conn, "Complete week 7 forum discussion", "Post a reply and respond to two classmates", "Medium", "2026-12-14")
    print(f"Task added with ID: {forum_id}")
    internet_id = add_task(conn, "Pay internet bill", "Pay before the due date to avoid a late fee", "Medium", "2026-12-17")
    print(f"Task added with ID: {internet_id}")
    library_id = add_task(conn, "Return library books", "Return the books to the campus library", "Low", "2026-12-19")
    print(f"Task added with ID: {library_id}")

    #Step 4: show all tasks
    print()
    print("=== All Tasks ===")
    display_tasks(get_all_tasks(conn))

    #Step 5: show only the pending tasks
    print()
    print("=== Pending Tasks ===")
    display_tasks(get_tasks_by_status(conn, "Pending"))

    #Step 6: move the study for finals task to "In Progress"
    print()
    updated = update_task_status(conn, finals_id, "In Progress")
    if updated:
        print(f"Status updated for task {finals_id}: {updated}")
    else:
        print(f"No task found with ID {finals_id}.")

    #Step 7: delete the library books task
    deleted = delete_task(conn, library_id)
    if deleted:
        print(f"Task {library_id} deleted: {deleted}")
    else:
        print(f"No task found with ID {library_id}.")

    #Step 8: show the final state of the database
    print()
    print("=== All Tasks ===")
    display_tasks(get_all_tasks(conn))

    #Step 9: close the connection
    conn.close()
