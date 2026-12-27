import os
import firebase_admin
from firebase_admin import credentials, firestore
import random

# Initialize Firebase (only once)
cred = credentials.Certificate(os.environ["GOOGLE_APPLICATION_CREDENTIALS"])  # Your Firebase admin key
try:
    firebase_admin.get_app()
except ValueError:
    firebase_admin.initialize_app(cred)

db = firestore.client()

def add_user(email):
    db.collection("users").document(email).set({"email": email}, merge=True)

def get_all_users():
    users_ref = db.collection("users")
    docs = users_ref.stream()
    return [doc.to_dict() for doc in docs]

def add_workout(title, description):
    db.collection("workouts").document(title).set({
        "title": title,
        "description": description
    })

def get_random_workout():
    workouts_ref = db.collection("workouts").stream()
    workouts = [doc.to_dict() for doc in workouts_ref]
    return random.choice(workouts) if workouts else None
