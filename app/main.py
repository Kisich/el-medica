from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.core.window import Window
from kivy.factory import Factory

# --- 1. IMPORTING YOUR SCREENS ---
from screens.login_screen import LoginScreen  # Ensure this is here
from screens.home_screen import HomeScreen
from screens.feed_screen import FeedScreen, MedicalCard
from screens.chat_screen import AIChatScreen
from screens.flashcard_screen import FlashcardScreen
from screens.content_screen import ContentViewerScreen
from screens.vault_screen import VaultScreen
from screens.resources_screen import ResourcesScreen

# Registering the MedicalCard so the Feed Screen can use it
Factory.register('MedicalCard', cls=MedicalCard)

class ElMedicaApp(MDApp):
    def build(self):
        # 2. APP THEMING
        self.theme_cls.primary_palette = "Teal" 
        self.theme_cls.accent_palette = "Red"   
        self.theme_cls.theme_style = "Light"

        # 3. SCREEN MANAGER CONFIGURATION (Define sm FIRST)
        sm = ScreenManager(transition=FadeTransition())
        
        # 4. ADDING SCREENS (Login first so it opens first)
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(FeedScreen(name='feed'))
        sm.add_widget(AIChatScreen(name='ai_chat'))
        sm.add_widget(FlashcardScreen(name='flashcards'))
        sm.add_widget(ContentViewerScreen(name='content_viewer'))
        sm.add_widget(VaultScreen(name='vault'))
        sm.add_widget(ResourcesScreen(name='resources'))
        
        return sm

if __name__ == '__main__':
    Window.size = (360, 640)
    ElMedicaApp().run()