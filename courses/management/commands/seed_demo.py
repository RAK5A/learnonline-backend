from textwrap import dedent

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from courses.models import Category, Choice, Course, Lesson, Question, Quiz, Unit

User = get_user_model()

# Demo accounts only, for local testing and the presentation.
DEMO_PASSWORD = 'demo12345'

# Some categories stay empty on purpose, so the catalog filter has choices.
CATEGORIES = ['Programming', 'Web Development', 'Data Science', 'Design']


def md(text):
    """Remove the indentation Python code needs, so the Markdown starts at column 0."""
    return dedent(text).strip()


# Course -> units -> lessons -> one quiz each.
# A quiz question is (question text, [(choice text, is_correct), ...]).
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
]


def make_user(username, first_name, last_name, group_name, is_staff):
    """Create a demo user once; on later runs, leave the existing one alone."""
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            'email': f'{username}@example.com',
            'first_name': first_name,
            'last_name': last_name,
            'is_staff': is_staff,  # instructors need this to log in to the Django admin
        },
    )
    if created:
        user.set_password(DEMO_PASSWORD)
        user.save()
    user.groups.add(Group.objects.get(name=group_name))
    return user


class Command(BaseCommand):
    help = 'Create demo accounts, categories and sample courses (safe to run again)'

    @transaction.atomic  # all or nothing: a crash halfway leaves no half-built course
    def handle(self, *args, **options):
        call_command('setup_roles', stdout=self.stdout)

        instructor = make_user('demo_instructor', 'Demo', 'Instructor', 'Instructor', is_staff=True)
        make_user('demo_student', 'Demo', 'Student', 'Student', is_staff=False)

        categories = {name: Category.objects.get_or_create(name=name)[0] for name in CATEGORIES}

        for data in COURSES:
            if Course.objects.filter(title=data['title']).exists():
                self.stdout.write(f'Skipped "{data["title"]}" (already exists).')
                continue

            course = Course.objects.create(
                title=data['title'],
                description=data['description'],
                category=categories[data['category']],
                instructor=instructor,
                status=Course.Status.PUBLISHED,
            )
            for unit_order, unit_data in enumerate(data['units'], start=1):
                unit = Unit.objects.create(course=course, title=unit_data['title'], order=unit_order)
                for lesson_order, lesson_data in enumerate(unit_data['lessons'], start=1):
                    lesson = Lesson.objects.create(
                        course=course,
                        unit=unit,
                        title=lesson_data['title'],
                        content=lesson_data['content'],
                        order=lesson_order,
                    )
                    quiz_title, questions = lesson_data['quiz']
                    quiz = Quiz.objects.create(lesson=lesson, title=quiz_title)
                    for question_text, choices in questions:
                        question = Question.objects.create(quiz=quiz, text=question_text)
                        for choice_text, is_correct in choices:
                            Choice.objects.create(question=question, text=choice_text, is_correct=is_correct)

            self.stdout.write(self.style.SUCCESS(f'Created "{course.title}".'))

        self.stdout.write(self.style.SUCCESS(
            f'Done. Demo logins: demo_instructor / demo_student, password "{DEMO_PASSWORD}".'
        ))
