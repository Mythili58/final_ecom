def account_activation_email(email, token):
    print(f"Send activation email to {email} with token link:")
    print(f"http://localhost:8000/activate/?token={token}")
