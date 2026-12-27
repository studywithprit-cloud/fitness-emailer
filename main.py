"""Preview without credentials. Only --send accesses Firestore and SMTP."""
import argparse
import re
from smtplib import SMTPException


def dispatch(users, workout, send):
    if not workout or not workout.get("title") or not workout.get("description"):
        raise ValueError("Missing workout title or description")
    title = workout["title"].strip()
    if not title or "\n" in title or "\r" in title:
        raise ValueError("Invalid title")
    body = workout["description"].strip()
    if not body:
        raise ValueError("Empty description")
    counts = dict(sent=0, skipped=0, failed=0)
    # A conflicting opt-out takes precedence regardless of document order.
    users = list(users)
    blocked = {u["email"].strip().casefold() for u in users
               if isinstance(u, dict) and isinstance(u.get("email"), str)
               and (u.get("subscribed") is False or u.get("unsubscribed") is True)}
    seen = set()
    for user in users:
        if not isinstance(user, dict):
            counts["skipped"] += 1
            continue
        email = user.get("email")
        if not isinstance(email, str) or not re.fullmatch(r"[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+", email):
            counts["skipped"] += 1
            continue
        if user.get("subscribed") is not True or email.casefold() in blocked or email.casefold() in seen:
            counts["skipped"] += 1
            continue
        seen.add(email.casefold())
        try:
            send(email, "Daily workout - " + title, body)
        except (SMTPException, OSError):
            counts["failed"] += 1
        else:
            counts["sent"] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--send", action="store_true")
    if not parser.parse_args().send:
        dispatch([dict(email="demo@example.org", subscribed=True)],
                 dict(title="Sample", description="Your saved workout goes here."),
                 lambda _, subject, body: print("Preview", subject, body, sep="\n"))
        return
    from db import get_all_users, get_random_workout
    from emailer import send_email
    counts = dispatch(get_all_users(), get_random_workout(), send_email)
    print(counts)
    if counts["failed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
