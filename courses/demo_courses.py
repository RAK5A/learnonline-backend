"""The sample courses that seed_demo creates. Lessons are written in Markdown."""
from textwrap import dedent


def md(text):
    """Remove the indentation Python code needs, so the Markdown starts at column 0."""
    return dedent(text).strip()


# Course -> units -> lessons -> one quiz each.
# A quiz question is (question text, [(choice text, is_correct), ...]).
# Write the correct choice first: seed_demo mixes the order.
COURSES = [
    {
        'title': 'Python Basics',
        'category': 'Programming',
        'description': 'A friendly first course in Python: variables, decisions, loops and functions, with small examples you can run yourself.',
        'units': [
            {
                'title': 'Getting Started',
                'lessons': [
                    {
                        'title': 'What is Python?',
                        'content': md('''
                            Python is a programming language known for **clean, readable code**.
                            It is used for websites, data analysis, automation and more.

                            **Why beginners like it:**
                            - The code reads almost like English.
                            - You can run one line at a time to experiment.
                            - A huge community means help is easy to find.

                            Your first program prints a message:

                            ```python
                            print("Hello, LearnOnline!")
                            ```
                        '''),
                        'quiz': ('What is Python? Quiz', [
                            ('Which function shows text on the screen?',
                             [('print()', True), ('show()', False), ('echo()', False)]),
                            ('What is Python best known for?',
                             [('Readable code', True), ('Being only for games', False), ('Needing no computer', False)]),
                        ]),
                    },
                    {
                        'title': 'Variables and Types',
                        'content': md('''
                            A **variable** is a labeled box that stores a value.
                            You create one by giving it a value with `=`.

                            ```python
                            name = "Dara"      # str (text)
                            age = 20           # int (whole number)
                            height = 1.72      # float (decimal number)
                            is_student = True  # bool (True or False)

                            print(name, "is", age, "years old")
                            ```

                            **Key point:** Python works out the type by itself, so you never write it.
                            Use `type(age)` to check a value's type.
                        '''),
                        'quiz': ('Variables and Types Quiz', [
                            ('Which line stores the number 20 in a variable called age?',
                             [('age = 20', True), ('int age := 20', False), ('var age 20', False)]),
                            ('What type is the value "hello"?',
                             [('str', True), ('int', False), ('bool', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'Control Flow',
                'lessons': [
                    {
                        'title': 'Making Decisions with if',
                        'content': md('''
                            An `if` statement runs code **only when a condition is true**.
                            Python uses **indentation** (4 spaces) to show which lines belong inside.

                            ```python
                            score = 75

                            if score >= 50:
                                print("You passed!")
                            else:
                                print("Try again.")
                            ```

                            Use `elif` to check more conditions in order.
                        '''),
                        'quiz': ('Making Decisions Quiz', [
                            ('How does Python show the code inside an if block?',
                             [('Indentation', True), ('Curly braces', False), ('Semicolons', False)]),
                            ('Which keyword checks another condition after if?',
                             [('elif', True), ('elseif', False), ('then', False)]),
                        ]),
                    },
                    {
                        'title': 'Loops',
                        'content': md('''
                            Loops **repeat** code so you don't have to write it many times.

                            A `for` loop runs once for each item:

                            ```python
                            fruits = ["mango", "banana", "durian"]
                            for fruit in fruits:
                                print("I like", fruit)
                            ```

                            A `while` loop runs **as long as** a condition stays true:

                            ```python
                            count = 3
                            while count > 0:
                                print(count)
                                count = count - 1
                            print("Go!")
                            ```
                        '''),
                        'quiz': ('Loops Quiz', [
                            ('Which loop runs once for each item in a list?',
                             [('for', True), ('if', False), ('def', False)]),
                            ('When does a while loop stop?',
                             [('When its condition becomes false', True), ('After exactly 10 runs', False), ('Never', False)]),
                        ]),
                    },
                    {
                        'title': 'Functions',
                        'content': md('''
                            A **function** is a reusable block of code with a name.
                            Define it with `def`, and send a result back with `return`.

                            ```python
                            def add(a, b):
                                return a + b

                            total = add(3, 4)
                            print(total)  # 7
                            ```

                            **Why use functions?**
                            - Write the logic once, use it many times.
                            - Give a clear name to a piece of work.
                        '''),
                        'quiz': ('Functions Quiz', [
                            ('Which keyword defines a function?',
                             [('def', True), ('func', False), ('function', False)]),
                            ('What does return do?',
                             [('Sends a value back to the caller', True), ('Prints the value', False), ('Deletes the function', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
    {
        'title': 'Web Development Basics',
        'category': 'Web Development',
        'description': 'How websites work, and the three languages every web page is built from: HTML, CSS and JavaScript.',
        'units': [
            {
                'title': 'How the Web Works',
                'lessons': [
                    {
                        'title': 'Requests and Responses',
                        'content': md('''
                            When you open a website, two computers talk:

                            1. Your **browser** sends a **request** to a server.
                            2. The **server** sends back a **response**, usually an HTML page.
                            3. The browser reads the HTML, CSS and JavaScript and shows the page.

                            **Analogy:** the browser is a customer ordering at a counter,
                            and the server is the kitchen that prepares the order.
                        '''),
                        'quiz': ('Requests and Responses Quiz', [
                            ('What does a browser send to a server to get a page?',
                             [('A request', True), ('A compiler', False), ('A database', False)]),
                            ('What does the server usually send back?',
                             [('A response, often HTML', True), ('A new browser', False), ('A password', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'The Three Languages',
                'lessons': [
                    {
                        'title': 'HTML: The Structure',
                        'content': md('''
                            **HTML** describes what is on a page, using **tags**.

                            ```html
                            <h1>My First Page</h1>
                            <p>This is a paragraph.</p>
                            <a href="https://example.com">A link</a>
                            ```

                            - `<h1>` is a main heading.
                            - `<p>` is a paragraph.
                            - `<a>` is a link.
                        '''),
                        'quiz': ('HTML Quiz', [
                            ('Which language describes the structure of a page?',
                             [('HTML', True), ('CSS', False), ('SQL', False)]),
                            ('Which tag makes a link?',
                             [('<a>', True), ('<p>', False), ('<h1>', False)]),
                        ]),
                    },
                    {
                        'title': 'CSS: The Style',
                        'content': md('''
                            **CSS** controls how a page looks: colors, fonts, spacing and layout.

                            ```css
                            h1 {
                              color: royalblue;
                              font-size: 32px;
                            }

                            p {
                              line-height: 1.6;
                            }
                            ```

                            A CSS **rule** has a **selector** (`h1`) and **properties** (`color`, `font-size`).
                        '''),
                        'quiz': ('CSS Quiz', [
                            ('Which language controls colors and spacing?',
                             [('CSS', True), ('HTML', False), ('Python', False)]),
                            ('In the rule h1 { color: red; }, what is h1?',
                             [('The selector', True), ('The property', False), ('The value', False)]),
                        ]),
                    },
                    {
                        'title': 'JavaScript: The Behavior',
                        'content': md('''
                            **JavaScript** makes pages interactive: it reacts to clicks,
                            changes what is shown and talks to servers.

                            ```javascript
                            const button = document.querySelector("button");

                            button.addEventListener("click", () => {
                              alert("Thanks for clicking!");
                            });
                            ```

                            Declare variables with `const` (can't be reassigned) or `let` (can be).
                        '''),
                        'quiz': ('JavaScript Quiz', [
                            ('What is JavaScript mainly used for on a web page?',
                             [('Making it interactive', True), ('Replacing HTML', False), ('Only choosing colors', False)]),
                            ('Which keyword declares a variable that cannot be reassigned?',
                             [('const', True), ('let', False), ('var', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
    {
        'title': 'Git and GitHub Basics',
        'category': 'Programming',
        'description': 'Save every version of your work, undo mistakes safely, and share code with a team using Git and GitHub.',
        'units': [
            {
                'title': 'Saving Your Work',
                'lessons': [
                    {
                        'title': 'What is Version Control?',
                        'content': md('''
                            **Version control** records the history of your files, so you can see
                            what changed, when, and go back if something breaks.

                            Without it, folders often end up like this:

                            ```text
                            report.docx
                            report-final.docx
                            report-final-REAL.docx
                            ```

                            **Git** is the most widely used version control tool. It runs on your computer.
                            **GitHub** is a website that stores Git projects online, so you can share them.

                            **Analogy:** Git is like save points in a game. You can always return to an earlier one.
                        '''),
                        'quiz': ('Version Control Quiz', [
                            ('What does version control record?',
                             [('The history of changes to files', True), ('Your passwords', False), ('The speed of your computer', False)]),
                            ('What is GitHub?',
                             [('A website that stores Git projects online', True), ('A programming language', False), ('A text editor', False)]),
                            ('Where does Git itself run?',
                             [('On your own computer', True), ('Only on GitHub', False), ('Only on a phone', False)]),
                        ]),
                    },
                    {
                        'title': 'Your First Commit',
                        'content': md('''
                            A **commit** is one saved version of your project, with a short message.

                            ```bash
                            git init
                            git add .
                            git commit -m "Add home page"
                            ```

                            1. `git init` turns the folder into a Git **repository**. You do this once.
                            2. `git add .` chooses which changes go into the next commit (`.` means all of them).
                            3. `git commit` saves them, with a message that says what changed.

                            **Tip:** write messages that finish the sentence "This commit will...",
                            such as *Add login form* or *Fix wrong total*.
                        '''),
                        'quiz': ('First Commit Quiz', [
                            ('Which command turns a folder into a Git repository?',
                             [('git init', True), ('git commit', False), ('git start', False)]),
                            ('What does git add do?',
                             [('Chooses changes for the next commit', True), ('Uploads files to GitHub', False), ('Deletes old versions', False)]),
                            ('Which is the most helpful commit message?',
                             [('Fix wrong total in cart', True), ('stuff', False), ('asdf', False)]),
                        ]),
                    },
                    {
                        'title': 'Checking Status and History',
                        'content': md('''
                            These commands only **look** at your project, so they are always safe to run:

                            | Command | Shows |
                            |---|---|
                            | `git status` | Files that changed since the last commit |
                            | `git diff` | The exact lines that changed |
                            | `git log --oneline` | The list of commits, newest first |

                            Example of `git log --oneline`:

                            ```text
                            a41c9e2 Fix wrong total
                            7be0d13 Add home page
                            ```

                            The short code at the start is the commit's **id**.
                        '''),
                        'quiz': ('Status and History Quiz', [
                            ('Which command lists the files that changed?',
                             [('git status', True), ('git init', False), ('git push', False)]),
                            ('Which command shows past commits?',
                             [('git log', True), ('git add', False), ('git clone', False)]),
                            ('What does git diff show?',
                             [('The exact lines that changed', True), ('The size of the project', False), ('Who is online', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'Working with Others',
                'lessons': [
                    {
                        'title': 'Branches',
                        'content': md('''
                            A **branch** is a separate line of work. You can try a new idea
                            without touching the version that already works.

                            ```bash
                            git switch -c dark-theme
                            # ...edit files and commit...
                            git switch main
                            git merge dark-theme
                            ```

                            - `git switch -c dark-theme` creates a branch and moves to it.
                            - `git switch main` goes back to the main branch.
                            - `git merge dark-theme` brings the finished work into `main`.
                        '''),
                        'quiz': ('Branches Quiz', [
                            ('Why use a branch?',
                             [('To work without breaking the main version', True), ('To make files smaller', False), ('To delete history', False)]),
                            ('Which command brings a branch into the current one?',
                             [('git merge', True), ('git status', False), ('git init', False)]),
                            ('What does the -c in git switch -c do?',
                             [('Creates a new branch', True), ('Cancels the last commit', False), ('Copies the project to GitHub', False)]),
                        ]),
                    },
                    {
                        'title': 'Push, Pull and Clone',
                        'content': md('''
                            A **remote** is a copy of your repository stored somewhere else, usually GitHub.

                            ```bash
                            git clone https://github.com/example/project.git
                            git push
                            git pull
                            ```

                            - `git clone` downloads a whole project for the first time.
                            - `git push` uploads your new commits.
                            - `git pull` downloads new commits made by others.

                            **Good habit:** pull before you start working, push when you finish.
                        '''),
                        'quiz': ('Push, Pull and Clone Quiz', [
                            ('Which command uploads your commits?',
                             [('git push', True), ('git pull', False), ('git diff', False)]),
                            ('Which command downloads a project for the first time?',
                             [('git clone', True), ('git add', False), ('git merge', False)]),
                            ('What is a remote?',
                             [('A copy of the repository stored elsewhere', True), ('A deleted file', False), ('A commit message', False)]),
                        ]),
                    },
                    {
                        'title': 'Files You Should Not Commit',
                        'content': md('''
                            Some files should never go into a repository:

                            - **Secrets**, such as passwords and keys in a `.env` file.
                            - **Folders that can be rebuilt**, such as `node_modules/`.
                            - **Files made by your computer**, such as caches.

                            List them in a file named `.gitignore`:

                            ```text
                            .env
                            node_modules/
                            __pycache__/
                            ```

                            **Warning:** `.gitignore` only works for files that were never committed.
                            If a password was pushed, change the password, because it stays in the history.
                        '''),
                        'quiz': ('Gitignore Quiz', [
                            ('Which file lists what Git should skip?',
                             [('.gitignore', True), ('README.md', False), ('index.html', False)]),
                            ('Which file should never be committed?',
                             [('.env with passwords', True), ('README.md', False), ('style.css', False)]),
                            ('A password was pushed to GitHub. What should you do?',
                             [('Change the password', True), ('Only delete the file', False), ('Nothing', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
    {
        'title': 'Databases and SQL',
        'category': 'Data Science',
        'description': 'Learn how data is stored in tables, and how to find, add, change and combine it with SQL.',
        'units': [
            {
                'title': 'Reading Data',
                'lessons': [
                    {
                        'title': 'Tables, Rows and Columns',
                        'content': md('''
                            A **database** stores data so that programs can find it quickly.
                            Most databases keep data in **tables**, which look like spreadsheets.

                            A table named `students`:

                            | id | name | city | score |
                            |---|---|---|---|
                            | 1 | Dara | Phnom Penh | 82 |
                            | 2 | Sokha | Siem Reap | 91 |
                            | 3 | Bopha | Battambang | 67 |

                            - Each **row** is one student.
                            - Each **column** is one fact about every student.
                            - The `id` is the **primary key**: a different value for every row.
                        '''),
                        'quiz': ('Tables Quiz', [
                            ('What does one row in the students table hold?',
                             [('One student', True), ('All the names', False), ('The whole database', False)]),
                            ('What is special about a primary key?',
                             [('It is different for every row', True), ('It is always a name', False), ('It is always empty', False)]),
                            ('In the table above, what is "city"?',
                             [('A column', True), ('A row', False), ('A database', False)]),
                        ]),
                    },
                    {
                        'title': 'SELECT: Asking Questions',
                        'content': md('''
                            **SQL** is the language for talking to a database.
                            `SELECT` reads data without changing it.

                            ```sql
                            SELECT name, score
                            FROM students;
                            ```

                            Result:

                            | name | score |
                            |---|---|
                            | Dara | 82 |
                            | Sokha | 91 |
                            | Bopha | 67 |

                            Use `*` to get every column:

                            ```sql
                            SELECT * FROM students;
                            ```
                        '''),
                        'quiz': ('SELECT Quiz', [
                            ('Which keyword reads data from a table?',
                             [('SELECT', True), ('DELETE', False), ('PRINT', False)]),
                            ('What does the * mean in SELECT *?',
                             [('Every column', True), ('Multiply', False), ('Only the first row', False)]),
                            ('Which keyword names the table to read?',
                             [('FROM', True), ('WITH', False), ('TABLE', False)]),
                        ]),
                    },
                    {
                        'title': 'Filtering and Sorting',
                        'content': md('''
                            `WHERE` keeps only the rows that match a condition.
                            `ORDER BY` sorts the result.

                            ```sql
                            SELECT name, score
                            FROM students
                            WHERE score >= 80
                            ORDER BY score DESC;
                            ```

                            Result:

                            | name | score |
                            |---|---|
                            | Sokha | 91 |
                            | Dara | 82 |

                            - `DESC` means highest first. Without it, the lowest comes first.
                            - Combine conditions with `AND` and `OR`.
                            - Text goes in single quotes: `WHERE city = 'Siem Reap'`.
                        '''),
                        'quiz': ('Filtering and Sorting Quiz', [
                            ('Which keyword keeps only matching rows?',
                             [('WHERE', True), ('ORDER BY', False), ('FROM', False)]),
                            ('What does ORDER BY score DESC do?',
                             [('Sorts from highest to lowest', True), ('Deletes low scores', False), ('Sorts from lowest to highest', False)]),
                            ('Which condition is written correctly?',
                             [("city = 'Siem Reap'", True), ('city = Siem Reap', False), ('city is (Siem Reap)', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'Changing and Combining Data',
                'lessons': [
                    {
                        'title': 'INSERT, UPDATE and DELETE',
                        'content': md('''
                            Three commands change the data in a table:

                            ```sql
                            INSERT INTO students (name, city, score)
                            VALUES ('Vanna', 'Kampot', 75);

                            UPDATE students
                            SET score = 70
                            WHERE id = 3;

                            DELETE FROM students
                            WHERE id = 1;
                            ```

                            **Warning:** always check the `WHERE` part. Without it,
                            `UPDATE` and `DELETE` affect **every row** in the table.

                            **Tip:** run a `SELECT` with the same `WHERE` first, to see which rows match.
                        '''),
                        'quiz': ('Changing Data Quiz', [
                            ('Which command adds a new row?',
                             [('INSERT', True), ('UPDATE', False), ('SELECT', False)]),
                            ('What happens if you run DELETE without WHERE?',
                             [('Every row is deleted', True), ('Nothing happens', False), ('Only the first row is deleted', False)]),
                            ('Which command changes an existing row?',
                             [('UPDATE', True), ('INSERT', False), ('ORDER BY', False)]),
                        ]),
                    },
                    {
                        'title': 'Counting and Grouping',
                        'content': md('''
                            SQL can calculate for you:

                            ```sql
                            SELECT COUNT(*) AS total, AVG(score) AS average
                            FROM students;
                            ```

                            `GROUP BY` calculates once **for each group**, such as each city:

                            ```sql
                            SELECT city, COUNT(*) AS students
                            FROM students
                            GROUP BY city;
                            ```

                            Common functions: `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`.

                            `AS` gives the result column a readable name.
                        '''),
                        'quiz': ('Counting and Grouping Quiz', [
                            ('Which function counts rows?',
                             [('COUNT', True), ('SUM', False), ('MAX', False)]),
                            ('What does GROUP BY city do?',
                             [('Calculates once for each city', True), ('Deletes repeated cities', False), ('Renames the city column', False)]),
                            ('What does AVG(score) return?',
                             [('The average score', True), ('The highest score', False), ('The number of scores', False)]),
                        ]),
                    },
                    {
                        'title': 'Joining Two Tables',
                        'content': md('''
                            Good databases split data into several tables and **link** them,
                            so the same fact is never typed twice.

                            An `enrollments` table can point to a student by id:

                            | id | student_id | course |
                            |---|---|---|
                            | 1 | 1 | Biology |
                            | 2 | 2 | History |

                            `student_id` is a **foreign key**: it holds the `id` of a row in another table.
                            `JOIN` combines both tables:

                            ```sql
                            SELECT students.name, enrollments.course
                            FROM enrollments
                            JOIN students ON students.id = enrollments.student_id;
                            ```

                            Result: *Dara, Biology* and *Sokha, History*.
                        '''),
                        'quiz': ('Joining Tables Quiz', [
                            ('What does a foreign key hold?',
                             [('The id of a row in another table', True), ('A password', False), ('A sorted list', False)]),
                            ('Which keyword combines two tables?',
                             [('JOIN', True), ('SPLIT', False), ('WHERE', False)]),
                            ('Why split data into linked tables?',
                             [('So the same fact is not stored twice', True), ('So it takes longer to read', False), ('So it cannot be changed', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
    {
        'title': 'Data Analysis for Beginners',
        'category': 'Data Science',
        'description': 'Turn raw numbers into clear answers: ask good questions, clean your data, summarize it and choose the right chart.',
        'units': [
            {
                'title': 'Preparing Data',
                'lessons': [
                    {
                        'title': 'Starting with a Question',
                        'content': md('''
                            Data analysis means using data to **answer a question**.
                            A clear question tells you which data you need.

                            | Vague | Clear |
                            |---|---|
                            | Are sales good? | Did sales in June grow compared with May? |
                            | Do students like the course? | How many students finished the course? |

                            The usual steps:

                            1. **Ask** a clear question.
                            2. **Collect** the data.
                            3. **Clean** it.
                            4. **Analyze** it.
                            5. **Share** the answer.
                        '''),
                        'quiz': ('Good Questions Quiz', [
                            ('What should come first in data analysis?',
                             [('A clear question', True), ('A colorful chart', False), ('A new computer', False)]),
                            ('Which question is the clearest?',
                             [('Did sales grow from May to June?', True), ('Is business okay?', False), ('What about sales?', False)]),
                            ('Which step comes right after collecting data?',
                             [('Cleaning it', True), ('Sharing the answer', False), ('Deleting it', False)]),
                        ]),
                    },
                    {
                        'title': 'Types of Data',
                        'content': md('''
                            The type of data decides what you can do with it.

                            - **Numerical** data is measured or counted: age, price, temperature.
                            - **Categorical** data puts things in groups: city, color, blood type.

                            You can average prices, but you can't average cities. You can only **count** them.

                            **Watch out:** some numbers are really categories. A phone number is made
                            of digits, but an "average phone number" means nothing.
                        '''),
                        'quiz': ('Types of Data Quiz', [
                            ('Which one is numerical data?',
                             [('Price', True), ('City', False), ('Favorite color', False)]),
                            ('Which one is categorical data?',
                             [('Blood type', True), ('Height', False), ('Temperature', False)]),
                            ('Why should you not average phone numbers?',
                             [('They are labels, not amounts', True), ('They are too long', False), ('They are secret', False)]),
                        ]),
                    },
                    {
                        'title': 'Cleaning Data',
                        'content': md('''
                            Real data is messy. Look at this small table:

                            | name | city | age |
                            |---|---|---|
                            | Dara | Phnom Penh | 20 |
                            | Dara | Phnom Penh | 20 |
                            | Sokha | phnom penh | |
                            | Bopha | Kampot | 210 |

                            It has four common problems:

                            - **Duplicates:** Dara appears twice.
                            - **Different spelling:** "Phnom Penh" and "phnom penh" would count as two cities.
                            - **Missing values:** Sokha has no age.
                            - **Impossible values:** nobody is 210 years old.

                            **Key point:** never guess a missing value silently. Leave it out or ask, and write down what you did.
                        '''),
                        'quiz': ('Cleaning Data Quiz', [
                            ('What is a duplicate?',
                             [('The same record entered more than once', True), ('A missing value', False), ('A very large number', False)]),
                            ('An age of 210 is an example of what?',
                             [('An impossible value', True), ('A duplicate', False), ('A category', False)]),
                            ('What should you do about a missing value?',
                             [('Leave it out or ask, and note it', True), ('Invent a number', False), ('Hide the problem', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'Finding and Sharing Answers',
                'lessons': [
                    {
                        'title': 'Mean, Median and Mode',
                        'content': md('''
                            Three ways to describe a "typical" value:

                            - **Mean:** add everything and divide by how many there are.
                            - **Median:** the middle value after sorting.
                            - **Mode:** the value that appears most often.

                            ```python
                            from statistics import mean, median, mode

                            salaries = [300, 300, 350, 400, 2650]

                            print(mean(salaries))    # 800
                            print(median(salaries))  # 350
                            print(mode(salaries))    # 300
                            ```

                            One very large salary pulled the mean up to 800, although four of the five
                            people earn 400 or less. Here the **median** describes a typical person better.
                        '''),
                        'quiz': ('Mean, Median and Mode Quiz', [
                            ('What is the median?',
                             [('The middle value after sorting', True), ('The largest value', False), ('The most common value', False)]),
                            ('What is the mean of 2, 4 and 6?',
                             [('4', True), ('6', False), ('12', False)]),
                            ('Which one is pulled up most by a single huge value?',
                             [('The mean', True), ('The median', False), ('The mode', False)]),
                        ]),
                    },
                    {
                        'title': 'Choosing the Right Chart',
                        'content': md('''
                            Choose a chart by what you want to show:

                            | To show | Use |
                            |---|---|
                            | Comparison between groups | Bar chart |
                            | Change over time | Line chart |
                            | Parts of a whole | Pie chart, with only a few slices |
                            | Relationship between two numbers | Scatter plot |

                            **Good chart habits:**
                            - Give it a title that says what it shows.
                            - Label the axes, with units.
                            - Start bar charts at zero, or small differences look huge.
                        '''),
                        'quiz': ('Charts Quiz', [
                            ('Which chart best shows change over time?',
                             [('Line chart', True), ('Pie chart', False), ('Scatter plot', False)]),
                            ('Which chart best compares sales of five shops?',
                             [('Bar chart', True), ('Pie chart with 50 slices', False), ('Scatter plot', False)]),
                            ('Why should a bar chart start at zero?',
                             [('Otherwise small differences look huge', True), ('It uses less ink', False), ('Charts cannot start elsewhere', False)]),
                        ]),
                    },
                    {
                        'title': 'Correlation Is Not Causation',
                        'content': md('''
                            Two things are **correlated** when they rise and fall together.
                            That doesn't prove that one **causes** the other.

                            **Example:** ice cream sales and swimming accidents both rise in hot months.
                            Ice cream doesn't cause accidents. The **hot weather** affects both.

                            Before saying "A causes B", ask:

                            1. Could something else cause both?
                            2. Could it be the other way around?
                            3. Could it be a coincidence?

                            Honest words help: write "is linked to" unless you have real proof of a cause.
                        '''),
                        'quiz': ('Correlation Quiz', [
                            ('What does correlation mean?',
                             [('Two things change together', True), ('One thing causes another', False), ('Two things are the same', False)]),
                            ('Why do ice cream sales and swimming accidents rise together?',
                             [('Hot weather affects both', True), ('Ice cream causes accidents', False), ('Accidents sell ice cream', False)]),
                            ('Which wording is safest without proof of a cause?',
                             [('is linked to', True), ('causes', False), ('always leads to', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
    {
        'title': 'UI Design Basics',
        'category': 'Design',
        'description': 'Design screens that look good and are easy to use: layout, color, text, buttons, forms and simple user testing.',
        'units': [
            {
                'title': 'Visual Foundations',
                'lessons': [
                    {
                        'title': 'What is UI Design?',
                        'content': md('''
                            **UI** (user interface) is everything a person sees and touches in an app:
                            buttons, text, pictures and menus.

                            **UX** (user experience) is how it feels to use the whole product.

                            **Analogy:** in a restaurant, the UI is the menu and the table setting.
                            The UX is the whole visit, including how long you waited.

                            A good interface is:
                            - **Clear:** people know what they can do.
                            - **Consistent:** the same things look and work the same way.
                            - **Forgiving:** mistakes are easy to undo.
                        '''),
                        'quiz': ('UI Design Quiz', [
                            ('What does UI stand for?',
                             [('User interface', True), ('Universal internet', False), ('Useful image', False)]),
                            ('Which one is part of the UI?',
                             [('A button', True), ('The electricity bill', False), ('The company name on a contract', False)]),
                            ('What does a consistent design mean?',
                             [('The same things look and work the same way', True), ('Every page has a new style', False), ('It never gets updated', False)]),
                        ]),
                    },
                    {
                        'title': 'Hierarchy and Spacing',
                        'content': md('''
                            **Visual hierarchy** shows people what to look at first. You create it with:

                            - **Size:** bigger things are seen first.
                            - **Weight and color:** bold or bright things stand out.
                            - **Position:** the top of a page gets more attention.

                            **White space** is the empty area around things. It isn't wasted:
                            it groups related items and makes text easier to read.

                            **Rule of thumb:** put related things close together, and leave more space between groups.

                            ```css
                            .card h2 { font-size: 24px; margin-bottom: 8px; }
                            .card p  { font-size: 16px; }
                            .card    { margin-bottom: 32px; }
                            ```
                        '''),
                        'quiz': ('Hierarchy and Spacing Quiz', [
                            ('What does visual hierarchy do?',
                             [('Shows what to look at first', True), ('Makes pages load faster', False), ('Hides mistakes', False)]),
                            ('What is white space for?',
                             [('Grouping items and making reading easier', True), ('Filling with more ads', False), ('Saving paper', False)]),
                            ('How should related items be placed?',
                             [('Close together', True), ('Far apart', False), ('On different pages', False)]),
                        ]),
                    },
                    {
                        'title': 'Color and Contrast',
                        'content': md('''
                            Start with a **small** palette:

                            1. One **main** color for buttons and links.
                            2. A few **grays** for text, borders and backgrounds.
                            3. **Meaning** colors: green for success, red for errors.

                            **Contrast** is the difference between the text and its background.
                            Light gray text on white looks stylish but is hard to read.
                            The accessibility guideline WCAG asks for a contrast of at least **4.5 to 1** for normal text.

                            **Don't rely on color alone.** Some people can't tell red from green,
                            so add an icon or a word, such as "Error".
                        '''),
                        'quiz': ('Color and Contrast Quiz', [
                            ('What is contrast?',
                             [('The difference between text and its background', True), ('The number of colors used', False), ('The size of the text', False)]),
                            ('What is the WCAG minimum contrast for normal text?',
                             [('4.5 to 1', True), ('1 to 1', False), ('100 to 1', False)]),
                            ('Why add a word or icon to an error, not only red?',
                             [('Some people cannot tell colors apart', True), ('Red is not allowed', False), ('Icons load faster', False)]),
                        ]),
                    },
                ],
            },
            {
                'title': 'Designing for People',
                'lessons': [
                    {
                        'title': 'Buttons and Forms',
                        'content': md('''
                            **Buttons** should say what happens when you click them:

                            | Unclear | Clear |
                            |---|---|
                            | OK | Save changes |
                            | Submit | Create account |

                            Give each screen **one** main button, and make the others quieter.

                            **Forms** are easier when you:
                            - ask only for what you really need;
                            - keep a visible label above each field;
                            - show the error next to the field, and say how to fix it.

                            *"Password needs at least 8 characters"* helps. *"Invalid input"* doesn't.
                        '''),
                        'quiz': ('Buttons and Forms Quiz', [
                            ('Which button label is the clearest?',
                             [('Create account', True), ('OK', False), ('Click', False)]),
                            ('Where should a form error appear?',
                             [('Next to the field it is about', True), ('On another page', False), ('Nowhere', False)]),
                            ('How many main buttons should a screen usually have?',
                             [('One', True), ('Five', False), ('As many as possible', False)]),
                        ]),
                    },
                    {
                        'title': 'Designing for Phones',
                        'content': md('''
                            Many people will open your site on a phone. **Responsive design**
                            means one page that adapts to every screen size.

                            Designing for the small screen first is called **mobile first**.
                            It forces you to decide what matters most.

                            ```css
                            .courses { display: grid; gap: 16px; }

                            @media (min-width: 768px) {
                              .courses { grid-template-columns: 1fr 1fr 1fr; }
                            }
                            ```

                            Here the courses are in one column on a phone, and three on wider screens.

                            **Remember fingers:** make buttons large enough to tap, about 44 pixels high,
                            with space between them.
                        '''),
                        'quiz': ('Designing for Phones Quiz', [
                            ('What does responsive design mean?',
                             [('The page adapts to the screen size', True), ('The page answers emails', False), ('The page only works on phones', False)]),
                            ('What does mobile first mean?',
                             [('Design the small screen first', True), ('Only build a phone app', False), ('Sell phones first', False)]),
                            ('Why should buttons be large on a phone?',
                             [('So they are easy to tap', True), ('To fill empty space', False), ('To use more battery', False)]),
                        ]),
                    },
                    {
                        'title': 'Testing with Users',
                        'content': md('''
                            You know your own design too well to see its problems.
                            **User testing** means watching other people try it.

                            A simple test:

                            1. Choose a **task**, such as "Find a course and enroll in it".
                            2. Ask a person to do it while **thinking out loud**.
                            3. Watch and take notes. **Don't help**, even when it's hard to stay quiet.
                            4. Fix the biggest problem, then test again.

                            Even a few people will find many of the main problems.

                            **Key point:** when a person gets lost, the design is at fault, not the person.
                        '''),
                        'quiz': ('User Testing Quiz', [
                            ('What should you do while a person tries your design?',
                             [('Watch and take notes', True), ('Show them where to click', False), ('Leave the room', False)]),
                            ('Which is a good test task?',
                             [('Find a course and enroll in it', True), ('Say that you like it', False), ('Look at the logo for an hour', False)]),
                            ('A tester gets lost. What does it mean?',
                             [('The design needs work', True), ('The tester is not smart', False), ('The test is over', False)]),
                        ]),
                    },
                ],
            },
        ],
    },
]
