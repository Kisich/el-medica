from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFillRoundFlatIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.card import MDCard
from kivy.uix.anchorlayout import AnchorLayout
from database import Database

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Initialize Database connection
        self.db = Database()
        
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # 1. Top Bar with Logout
        toolbar = MDTopAppBar(
            title="EL MEDICA", 
            elevation=2,
            right_action_items=[["logout", lambda x: self.logout()]]
        )
        layout.add_widget(toolbar)

        # 2. Welcome Header
        header = MDBoxLayout(orientation='vertical', padding="20dp", adaptive_height=True)
        self.welcome_label = MDLabel(
            text="Welcome back!", 
            font_style="H5", 
            bold=True
        )
        header.add_widget(self.welcome_label)
        layout.add_widget(header)

        # 3. PROGRESS CARD
        # This displays your database stats
        stats_padding = MDBoxLayout(padding="20dp", adaptive_height=True)
        stats_card = MDCard(
            radius=[15,], padding="15dp", size_hint=(1, None), height="80dp",
            md_bg_color=[0, 0.47, 0.45, 1], elevation=2
        )
        
        self.stats_label = MDLabel(
            text="Daily Goal: 0/10 Cards Mastered",
            theme_text_color="Custom",
            text_color=[1, 1, 1, 1],
            halign="center",
            bold=True,
            font_style="Subtitle1"
        )
        stats_card.add_widget(self.stats_label)
        stats_padding.add_widget(stats_card)
        layout.add_widget(stats_padding)

        # 4. Navigation Menu
        # AnchorLayout keeps the buttons centered regardless of screen size
        menu_anchor = AnchorLayout(anchor_x='center', anchor_y='center', padding="20dp")
        button_box = MDBoxLayout(orientation='vertical', spacing="15dp", adaptive_height=True, size_hint_x=0.9)

        # Config for buttons: (Text, Icon, Screen Name, Background Color)
        menu_data = [
            ("RESOURCES & CASES", "newspaper", "resources", [0.1, 0.4, 0.8, 1]),
            ("LECTURE VAULT", "folder-zip", "vault", [0.5, 0.2, 0.7, 1]),
            ("MED-FLASH CARDS", "cards-playing-outline", "flashcards", [0.8, 0.4, 0, 1]),
            ("AI ASSISTANT", "robot", "ai_chat", [0, 0.47, 0.45, 1])
        ]

        for text, icon, target, color in menu_data:
            btn = MDFillRoundFlatIconButton(
                text=text, 
                icon=icon, 
                size_hint_x=1, 
                md_bg_color=color,
                on_release=lambda x, t=target: self.change_screen(t)
            )
            button_box.add_widget(btn)

        menu_anchor.add_widget(button_box)
        layout.add_widget(menu_anchor)
        
        self.add_widget(layout)

    def on_enter(self):
        """
        Refreshes stats from Supabase using the real logged-in User ID.
        """
        from kivy.app import App # Import here to ensure we get the latest App state
        
        active_user_id = App.get_running_app().user_id
        
        if not active_user_id:
            print("Home: No active user_id found yet.")
            return

        try:
            # FIXED: Now using the real UUID instead of placeholder 1
            count = self.db.get_mastered_count(active_user_id) 
            self.stats_label.text = f"Daily Goal: {count}/10 Cards Mastered"
            
            if count >= 10:
                self.stats_label.text += " 🏆 Goal Reached!"
        except Exception as e:
            print(f"Error updating stats: {e}")

    def update_welcome_text(self, name):
        """Called by LoginScreen upon successful login"""
        self.welcome_label.text = f"Welcome back, {name.capitalize()}!"

    def change_screen(self, screen_name):
        self.manager.current = screen_name

    def logout(self):
        # Clear sensitive data and return to login
        self.manager.current = 'login'