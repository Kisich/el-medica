from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.core.window import Window
from kivy.factory import Factory

# --- 1. IMPORTING YOUR SCREENS ---
from screens.home_screen import HomeScreen
from screens.feed_screen import FeedScreen, MedicalCard
from screens.chat_screen import AIChatScreen
from screens.flashcard_screen import FlashcardScreen
from screens.content_screen import ContentViewerScreen

# Registering the MedicalCard so the Feed Screen can use it
Factory.register('MedicalCard', cls=MedicalCard)

class ElMedicaApp(MDApp):
    def build(self):
        # 2. APP THEMING
        self.theme_cls.primary_palette = "Teal" 
        self.theme_cls.accent_palette = "Red"   
        self.theme_cls.theme_style = "Light"

        # 3. SCREEN MANAGER CONFIGURATION
        # FadeTransition makes the app feel smoother than a sharp cut
        sm = ScreenManager(transition=FadeTransition())
        
        # Adding all app modules
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(FeedScreen(name='feed'))
        sm.add_widget(AIChatScreen(name='ai_chat'))
        sm.add_widget(FlashcardScreen(name='flashcards'))
        sm.add_widget(ContentViewerScreen(name='content_viewer'))
        
        return sm

if __name__ == '__main__':
    # 4. SIMULATE MOBILE PHONE SCREEN (Portrait)
    # This prevents the app from opening as a giant wide desktop window
    Window.size = (360, 640)
    ElMedicaApp().run()