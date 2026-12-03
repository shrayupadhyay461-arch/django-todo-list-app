# My To-Do List (Django)

A To-Do List web application built with Django that lets you add, view, edit, complete and delete daily tasks.

## Features
- Home page with a simple table of all tasks: title, description, creation date and status
- Add a task (title + description) using a Django ModelForm
- Edit an existing task
- Mark a task as completed or back to pending
- Delete a task (with a confirmation page)
- Completed tasks shown with a light green row and a struck-through title; pending tasks in a plain white row
- Empty-state message when there are no tasks
- A short confirmation message after each action

## Run it
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

Run the tests with `python manage.py test tasks`.

## Project structure
```
todo_project/
├── manage.py
├── todo_project/          # project settings and root URLs
├── tasks/                 # the to-do app
│   ├── models.py          # Task model
│   ├── forms.py           # TaskForm (ModelForm)
│   ├── views.py           # list, create, update, toggle, delete
│   ├── urls.py            # URL patterns
│   ├── admin.py
│   ├── tests.py           # 8 automated tests
│   ├── templates/tasks/   # base, list, form, delete confirmation
│   └── static/tasks/css/style.css
└── screenshots/
```

## URL patterns and HTTP methods
| URL | View | Methods | Purpose |
|---|---|---|---|
| `/` | task_list | GET | Show all tasks |
| `/add/` | task_create | GET, POST | Show form / create task |
| `/<id>/edit/` | task_update | GET, POST | Show form / save changes |
| `/<id>/toggle/` | task_toggle | POST only | Switch completed ↔ pending |
| `/<id>/delete/` | task_delete | GET, POST | Confirm / delete task |

Every state-changing action uses POST, and every POST form includes `{% csrf_token %}`. Django's `CsrfViewMiddleware` is enabled, so a POST without a valid token is rejected with 403 (covered by a test).
