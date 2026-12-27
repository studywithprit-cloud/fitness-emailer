# Workout email dispatcher

Run python main.py for an offline preview using a fictional address and message. Run python -m unittest -v for simulated delivery tests. Both use the standard library.

## Optional delivery

Install requirements.txt and configure the environment variables listed in .env.example. Set GOOGLE_APPLICATION_CREDENTIALS to a private service account file outside the repository. The users collection requires an email and an explicit subscribed boolean set to true. Existing records without that flag are skipped. Only mark people subscribed after they opt in. Workout documents need a title and description.

Running python main.py --send reads Firestore and sends a real email per eligible address. It prints aggregate counts. Repeating a batch can send duplicates across runs.

## Verification

Run python -m unittest with no credentials. An explicit opt-out on any matching address suppresses the entire group. Adding an existing user preserves their subscription fields. Configure a separate unsubscribe process before using real mailing lists.
