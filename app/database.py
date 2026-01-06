import sqlite3
import hashlib

class Database:
    def __init__(self, db_name="el_medica.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # ... (keep your existing users table code) ...
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS flashcards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                question TEXT,
                answer TEXT,
                category TEXT,
                mastered INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        self.conn.commit()

    def mark_card_mastered(self, question, user_id=1):
        """Updates the card status in the DB."""
        self.cursor.execute(
            "UPDATE flashcards SET mastered = 1 WHERE question = ? AND user_id = ?",
            (question, user_id)
        )
        self.conn.commit()

    def get_mastered_count(self, user_id=1):
        """Returns how many cards this user has mastered."""
        self.cursor.execute(
            "SELECT COUNT(*) FROM flashcards WHERE mastered = 1 AND user_id = ?",
            (user_id,)
        )
        result = self.cursor.fetchone()
        return result[0] if result else 0    

    def add_flashcard(self, user_id, question, answer, category="General"):
        self.cursor.execute(
            "INSERT INTO flashcards (user_id, question, answer, category) VALUES (?, ?, ?, ?)",
            (user_id, question, answer, category)
        )
        self.conn.commit()

    def get_user_flashcards(self, user_id):
        self.cursor.execute("SELECT question, answer, mastered FROM flashcards WHERE user_id = ?", (user_id,))
        return self.cursor.fetchall()

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username, password, name):
        try:
            hashed_pw = self.hash_password(password)
            self.cursor.execute("INSERT INTO users (username, password, full_name) VALUES (?, ?, ?)", 
                                (username, hashed_pw, name))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def validate_user(self, username, password):
        hashed_pw = self.hash_password(password)
        self.cursor.execute("SELECT id, full_name FROM users WHERE username=? AND password=?", 
                            (username, hashed_pw))
        return self.cursor.fetchone() # Returns (id, name) if success, else None