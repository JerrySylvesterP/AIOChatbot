import os
import sqlite3

# Path to the database folder and file
db_folder = "database"
db_file = os.path.join(db_folder, "chatbot.db")

# Create folder if it doesn't exist
if not os.path.exists(db_folder):
    os.makedirs(db_folder)
    print(f"Created folder: {db_folder}")

# Connect to the SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect(db_file, check_same_thread=False)
print(f"Connected to database: {db_file}")

# Example: create a table if it doesn't exist
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user TEXT,
    bot TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')
conn.commit()
print("Database and table ready!")

# Function to save chat
def save_chat(user_msg, bot_msg):
    cursor.execute("INSERT INTO chats (user, bot) VALUES (?, ?)", (user_msg, bot_msg))
    conn.commit()
