# LearnOnline: Backend

The backend for LearnOnline, an online course and quiz platform. It is a REST API built with **Django** and **Django REST Framework**. The React frontend lives in a separate repository, [learnonline-frontend](https://github.com/RAK5A/learnonline-frontend), and talks to this API.

There are three kinds of users:
- **Students** browse courses, enroll, read lessons, mark them complete, and take quizzes.
- **Instructors** build courses (units, lessons, pictures, quizzes), submit them for review, and follow their students' progress.
- **The Admin** reviews and publishes courses and manages users, categories and featured courses through the website's admin panel.

## Tech stack

| Part | Used |
|---|---|
| Language | Python 3.12 or newer (developed on 3.14) |
| Framework | Django 6.1, Django REST Framework 3.18 |
| Login | JSON Web Tokens with `djangorestframework-simplejwt` |
| Other | `django-cors-headers` (lets the React app call the API), `python-dotenv` (reads `.env`), Pillow (picture uploads) |
| Database | SQLite (development) |

---

## Setup

The commands below are for **Windows PowerShell**, run from inside the `backend` folder. Commands for macOS and Linux are noted where they differ.

### 1. Create and turn on a virtual environment

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```

macOS/Linux: `python3 -m venv env` then `source env/bin/activate`.

Your prompt now starts with `(env)`. If PowerShell refuses to run the script, run this once and try again:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### 2. Install the packages

```powershell
pip install -r requirements.txt
```

### 3. Create the `.env` file

Copy the example file:

```powershell
Copy-Item .env.example .env
```

macOS/Linux: `cp .env.example .env`

Then make a secret key:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Paste it into `.env`, **inside single quotes**:

```
DJANGO_SECRET_KEY='paste-the-key-here'
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
CORS_ALLOWED_ORIGINS=http://localhost:5173
```

| Setting | Meaning |
|---|---|
| `DJANGO_SECRET_KEY` | Required. Signs login tokens. Keep it private; `.env` is never committed. |
| `DJANGO_DEBUG` | `True` for local development. Uploaded pictures are only served while this is `True`. |
| `DJANGO_ALLOWED_HOSTS` | Addresses the server answers to, comma-separated. |
| `CORS_ALLOWED_ORIGINS` | Address of the React app. Open the app at `http://localhost:5173`, not `127.0.0.1:5173`, so it matches. |

### 4. Create the database

```powershell
python manage.py migrate
```

This creates `db.sqlite3` with all the tables.

### 5. Add the roles and demo data

```powershell
python manage.py seed_demo
```

This creates:
- the Student and Instructor roles with their permissions;
- 4 categories;
- 6 sample courses with units, Markdown lessons and quizzes;
- two demo accounts.

It is safe to run again; it won't make duplicates.

To create only the roles, with no demo data, run `python manage.py setup_roles` instead.

### 6. Create the Admin account

```powershell
python manage.py createsuperuser
```

Enter a username, an email (optional) and a password. This account is **the Admin**. It can open the website's admin panel at `/admin-panel` and the Django admin at `/admin/`.

### 7. Start the server

```powershell
python manage.py runserver
```

The API is now at **http://127.0.0.1:8000/api/**. Leave this window open, then start the frontend (see its README).

### Demo accounts

| Username | Password | Role |
|---|---|---|
| `demo_instructor` | `demo12345` | Instructor (owns the sample courses) |
| `demo_student` | `demo12345` | Student |
| *(your superuser)* | *(your password)* | Admin |

These are for local testing only.

---

## Everyday commands

Turn on the virtual environment first (`.\env\Scripts\Activate.ps1`).

| Command | What it does |
|---|---|
| `python manage.py runserver` | Start the API at `http://127.0.0.1:8000` |
| `python manage.py test courses` | Run the automated tests |
| `python manage.py makemigrations` | Make a migration after changing `models.py` |
| `python manage.py migrate` | Apply migrations to the database |
| `python manage.py seed_demo` | Add the roles, demo accounts and sample courses |
| `python manage.py setup_roles` | Create or refresh the Student and Instructor roles only |
| `python manage.py createsuperuser` | Create an Admin account |

---

## Database files

The demo data also comes as ready-made files. They hold the roles, the two demo accounts, 5 categories and 7 courses with 44 lessons: everything `seed_demo` creates, plus the "Computer Hardware Basic" course. They contain no Admin account and no real users.

| File | Holds |
|---|---|
| `courses/fixtures/demo_data.json` | The demo data as a Django JSON fixture |
| `database/schema.sql` | Every table and index, with no data |
| `database/learnonline.sql` | The tables plus the demo data |

**Only load these into a new database.** The fixture overwrites existing rows that have the same id, which could include your Admin account. If you already have a `db.sqlite3`, move it somewhere safe first.

The SQL files are written for SQLite. For another database, such as PostgreSQL, use `migrate` and the JSON fixture.

**Load the JSON fixture** (instead of setup step 5):

```powershell
python manage.py migrate
python manage.py loaddata demo_data
```

**Or import the SQL file** (instead of setup steps 4 and 5):

```powershell
python -c "import sqlite3; sqlite3.connect('db.sqlite3').executescript(open('database/learnonline.sql', encoding='utf-8').read())"
```

**Add the pictures.** "Computer Hardware Basic" uses pictures, which are not in this repository. They come in `demo-media.zip`, handed in with the project. Copy it into the `backend` folder and unpack it there:

```powershell
Expand-Archive demo-media.zip -DestinationPath . -Force
```

macOS/Linux: `unzip demo-media.zip`

Without this step everything still works, but that course's pictures don't show.

Then continue with setup step 6 to create the Admin account.

---

## Project structure

```
backend/
├── manage.py
├── requirements.txt         packages to install
├── .env.example             template for .env (the real .env is never committed)
├── learn_online/            project settings
│   ├── settings.py          reads .env; REST framework, JWT, CORS, uploads
│   └── urls.py              /admin/, /api/ and /media/
├── courses/                 the app: everything LearnOnline does
│   ├── models.py            database tables
│   ├── serializers.py       turns models into JSON and checks input
│   ├── views.py             public, student and instructor endpoints
│   ├── admin_api.py         admin panel endpoints
│   ├── permissions.py       who may do what (IsInstructor, IsAdmin, ...)
│   ├── urls.py              every /api/ address
│   ├── admin.py             Django admin (instructors only see their own courses)
│   ├── tests.py             automated tests
│   ├── demo_courses.py      the sample courses that seed_demo creates
│   ├── fixtures/            demo_data.json, the demo data as JSON
│   └── management/commands/ setup_roles and seed_demo
├── database/                SQL exports: schema.sql and learnonline.sql
└── media/                   uploaded pictures (created automatically, not committed)
```

## Data model

| Model | Holds |
|---|---|
| `User` (Django's) | Accounts. The role comes from the user's group: **Student** or **Instructor**. The Admin is a superuser. |
| `Category` | A course category, such as "Programming" |
| `Course` | Title, description, category, instructor, optional cover picture, and `status` (`draft`, `pending` or `published`), plus the review note and the featured flag |
| `Unit` | A chapter of a course, in order |
| `Lesson` | A lesson in a unit, with Markdown content |
| `LessonImage` | A picture uploaded for a lesson, placed in the Markdown |
| `Quiz`, `Question`, `Choice` | One quiz per lesson; each question can have a picture and has one correct choice |
| `Enrollment` | A student joined a course |
| `LessonProgress` | A student completed a lesson |
| `Attempt` | A student's quiz score |
| `AdminAction` | The activity log of everything the Admin changes |

## Course review

Instructors can't publish on their own:

**Draft → Submit for review → Pending → the Admin approves → Published**

- The Admin can instead send a course back to Draft with a note explaining what to change.
- Instructors can withdraw a pending course, or unpublish a published one.
- Publishing again after unpublishing needs a new review.
- The Admin's own courses publish without review.

---

## API reference

Every address starts with `http://127.0.0.1:8000/api/`.

### Logging in

1. Send `POST auth/login/` with `{"username": "...", "password": "..."}`. The answer holds an `access` token and a `refresh` token.
2. Send the access token with every request, in this header:
   ```
   Authorization: Bearer <access token>
   ```
3. The access token lasts 1 hour. Get a new one from `POST auth/refresh/` with `{"refresh": "<refresh token>"}`. Refresh tokens last 7 days.

Too many login tries are paused (10 a minute; registration, 20 an hour). Deactivated accounts can't log in.

Who can use each endpoint, in the tables below:
- **Anyone**: no login needed.
- **Logged in**: any account.
- **Student**: a student enrolled in the course, where a course is involved.
- **Instructor**: the course's own instructor. The Admin may use these endpoints for every course.
- **Admin**: the superuser only.

### Accounts

| Method | Address | Who | What it does |
|---|---|---|---|
| POST | `auth/register/` | Anyone | Create a Student account: `username` (letters, numbers and `@ . + - _`), `email`, `password`, optional `first_name`, `last_name` |
| POST | `auth/login/` | Anyone | Log in; returns `access` and `refresh` tokens |
| POST | `auth/refresh/` | Anyone | Swap a refresh token for a new access token |
| GET | `me/` | Logged in | The current user's id, username, name and role (`student`, `instructor` or `admin`) |

### Public

| Method | Address | Who | What it does |
|---|---|---|---|
| GET | `categories/` | Anyone | All categories |
| GET | `courses/` | Anyone | Published courses. Filters: `?search=`, `?category=<id>`, `?featured=true` |
| GET | `courses/<id>/` | Anyone | Course details and the curriculum (titles only). For a logged-in student it also says whether they are enrolled. |

### Students

| Method | Address | Who | What it does |
|---|---|---|---|
| POST | `courses/<id>/enroll/` | Student | Enroll in a course |
| GET | `my-courses/` | Student | Enrolled courses with progress |
| GET | `courses/<id>/learn/` | Student (enrolled) | Units, and lessons with content and completion status |
| POST / DELETE | `courses/<id>/lessons/<lesson_id>/complete/` | Student (enrolled) | Mark a lesson complete / not complete |
| GET | `courses/<id>/lessons/<lesson_id>/quiz/` | Student (enrolled) | The quiz questions and choices (never the answers) |
| POST | `courses/<id>/lessons/<lesson_id>/quiz/submit/` | Student (enrolled) | Send `{"answers": {"<question id>": <choice id>}}`; returns `{"score", "total"}`. Answers `409` with `quiz_changed` if the instructor saved the quiz in the meantime; that try isn't counted. |
| GET | `my-attempts/` | Student | All of the student's quiz results |

### Instructors

Each instructor only sees their own courses. Courses can't be deleted (that would erase students' records); unpublish them instead.

| Method | Address | What it does |
|---|---|---|
| GET / POST | `instructor/courses/` | List my courses / create one (starts as a draft) |
| GET / PATCH | `instructor/courses/<id>/` | Read or edit a course. Upload a cover with a multipart PATCH (file field `cover_image`); remove it with `{"cover_image": null}`. |
| POST | `instructor/courses/<id>/status/` | `{"action": "submit"}`, `"withdraw"` or `"unpublish"`. Submitting needs at least one lesson. |
| GET / POST | `instructor/courses/<id>/units/` | List or add units |
| PATCH / DELETE | `instructor/courses/<id>/units/<unit_id>/` | Edit or delete a unit (its lessons stay, under "Other lessons") |
| GET / POST | `instructor/courses/<id>/lessons/` | List or add lessons |
| PATCH / DELETE | `instructor/courses/<id>/lessons/<lesson_id>/` | Edit or delete a lesson |
| GET / POST | `instructor/courses/<id>/lessons/<lesson_id>/images/` | List or upload lesson pictures (file field `image`, optional `caption`). The answer includes the Markdown snippet to paste into the lesson. |
| DELETE | `instructor/courses/<id>/lessons/<lesson_id>/images/<image_id>/` | Delete a lesson picture |
| GET / PUT / DELETE | `instructor/courses/<id>/lessons/<lesson_id>/quiz/` | Get, save or delete the lesson's quiz, including the correct answers. Saving replaces all questions; a question sent with its old `id` keeps its picture. |
| PUT / DELETE | `instructor/courses/<id>/lessons/<lesson_id>/quiz/questions/<question_id>/image/` | Upload (multipart, file field `image`) or remove a question's picture |
| GET | `instructor/courses/<id>/students/` | Enrolled students with progress and quiz scores |

### Admin

Every change here is written to the activity log. So is publishing or unpublishing when the Admin does it in the course editor.

| Method | Address | What it does |
|---|---|---|
| GET | `admin/stats/` | Totals, recent sign-ups, and per-course stats (students, average progress, average quiz score) |
| GET / POST | `admin/users/` | List users, 20 per page: `?search=`, `?role=student\|instructor\|admin`, `?active=true\|false`, `?page=`. POST creates an instructor account. |
| GET / PATCH | `admin/users/<id>/` | User details (enrollments and progress, or courses taught). PATCH changes `role` or `is_active`. |
| DELETE | `admin/enrollments/<id>/` | Remove a student from a course (their progress and quiz results are kept) |
| GET | `admin/courses/` | All courses with counts. `?status=pending` gives the review queue, oldest first. |
| PATCH | `admin/courses/<id>/` | Change `instructor`, `status` (`draft` or `published`) or `is_featured`. Publishing needs at least one lesson. |
| POST | `admin/courses/<id>/review/` | `{"decision": "approve"}` or `{"decision": "reject", "note": "..."}` for a pending course |
| GET / POST | `admin/categories/` | List or add categories |
| PATCH / DELETE | `admin/categories/<id>/` | Rename or delete a category |
| GET | `admin/activity/` | The activity log, newest first, 20 per page |

**Safety rules** (checked by the API):
1. The Admin can't change or deactivate their own account.
2. Superuser accounts can't be changed through the API. Make new Admins with `createsuperuser`.
3. An instructor who still owns courses can't be demoted; give the courses to another instructor first.
4. Upgrading a student who is enrolled in courses answers `409` with `needs_confirmation`. Send it again with `"confirm": true` to go ahead.
5. Accounts are deactivated, never deleted. A deactivated user is logged out at once.
6. A category that courses still use can't be deleted.

### Errors

Errors come back as JSON with the usual status codes:

| Code | Meaning |
|---|---|
| `400` | Bad input; the body says which field is wrong |
| `401` | Not logged in, or the token expired |
| `403` | Logged in, but not allowed |
| `404` | Not found, or not yours to see |
| `409` | Needs confirmation (see safety rule 4), or the quiz changed while it was being taken |
| `429` | Too many tries; wait and try again |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `KeyError: 'DJANGO_SECRET_KEY'` | `.env` is missing or not next to `manage.py`. Repeat setup step 3. |
| The React app shows a network or CORS error | Open the app at `http://localhost:5173` and check `CORS_ALLOWED_ORIGINS` in `.env`. |
| Pictures don't show | Check that `DJANGO_DEBUG=True` and that the `media/` folder exists. |
| `no such table` | Run `python manage.py migrate`. |
| An instructor can't see a course made in the Django admin | Set the course's instructor; courses made by the superuser have none by default. |
