import os
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, NoTransition
from kivy.core.window import Window

# Import your screens
from screens.login_screen import LoginScreen
from screens.home_screen import HomeScreen
from screens.vault_screen import VaultScreen
from screens.flashcard_screen import FlashcardScreen
from screens.resources_screen import ResourcesScreen
from screens.ai_chat_screen import AIChatScreen

# Set window size for desktop testing (matches mobile aspect ratio)
Window.size = (360, 640)

class ElMedicaApp(MDApp):
    # This variable will store the unique UUID from Supabase after login
    user_id = None 

    def build(self):
        """Initializes the app, theme, and screen manager."""
        self.theme_cls.primary_palette = "Teal"
        self.theme_cls.accent_palette = "Blue"
        self.theme_cls.theme_style = "Light"

        # Initialize Screen Manager
        self.sm = ScreenManager()

        # Add all screens to the manager
        # Note: We start on the 'login' screen
        self.sm.add_widget(LoginScreen(name='login'))
        self.sm.add_widget(HomeScreen(name='home'))
        self.sm.add_widget(VaultScreen(name='vault'))
        self.sm.add_widget(FlashcardScreen(name='flashcards'))
        self.sm.add_widget(ResourcesScreen(name='resources'))
        self.sm.add_widget(AIChatScreen(name='ai_chat'))

        return self.sm

    def logout(self):
        """Clears user data and returns to login screen."""
        self.user_id = None
        self.sm.current = 'login'

    def on_start(self):
        """Logic to run when the app launches."""
        print("El Medica is starting...")

if __name__ == "__main__":
    ElMedicaApp().run()