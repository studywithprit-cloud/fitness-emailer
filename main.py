from db import get_all_users, get_random_workout
from emailer import send_email

def send_daily_workouts():
    users = get_all_users()
    workout = get_random_workout()
    if not workout:
        print("No workouts found in database.")
        return
    subject = f"Your Daily Workout: {workout['title']}"
    body = f"Today's workout:\n\n{workout['description']}\n\nStay healthy!\n"
    for user in users:
        send_email(user["email"], subject, body)

if __name__ == "__main__":
    send_daily_workouts()