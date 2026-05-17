class SaveManager:

    def save_user(self, username, email):

        database = "REAL_DATABASE_CONNECTION"

        print(f"Saving {username} with {email} to {database}")