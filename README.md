# Workout Email Dispatcher

Read registered recipients and workout entries from Firestore, select a workout and prepare a message for each recipient.

**Python · Firestore · SMTP**

## How it works

`db.py` contains Firestore access helpers, `emailer.py` builds the email and `main.py` coordinates the recipient loop.

## Inspect the project

Use a virtual environment. The commands below check the files without importing the database module or sending email.

```powershell
python -m pip install -r requirements.txt
python -m py_compile db.py emailer.py main.py
```

## What to check

Review the `users` and workout collections in a disposable test project. Use an isolated mail sandbox or a mock SMTP client for integration work.

## Scope and limitations

The live entry point sends email. Configure `GOOGLE_APPLICATION_CREDENTIALS`, `EMAIL_ADDRESS` and `EMAIL_PASSWORD` through the process environment. Keep account files and recipient data outside this repository.
