from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFillRoundFlatIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.card import MDCard
from kivy.uix.anchorlayout import AnchorLayout

class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Main container - uses lowercase 'screens' logic
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # 1. Top Bar
        toolbar = MDTopAppBar(
            title="EL MEDICA",
            elevation=2,
        )
        toolbar.right_action_items = [["account-circle", lambda x: None]]
        layout.add_widget(toolbar)

        # 2. Welcome Header
        header = MDBoxLayout(
            orientation='vertical', 
            padding=["20dp", "20dp", "20dp", "10dp"], 
            adaptive_height=True
        )
        header.add_widget(MDLabel(
            text="Welcome back, Kelvin", 
            font_style="H5", 
            bold=True,
            theme_text_color="Primary"
        ))
        layout.add_widget(header)

        # 3. Progress Card
        stats_padding = MDBoxLayout(padding="20dp", adaptive_height=True)
        stats_card = MDCard(
            radius=[15, 15, 15, 15],
            padding="15dp",
            size_hint=(1, None),
            height="70dp",
            md_bg_color=[0, 0.47, 0.45, 1], # Medical Teal
            elevation=1
        )
        stats_card.add_widget(MDLabel(
            text="Daily Goal: 0/10 Cards Mastered",
            theme_text_color="Custom",
            text_color=[1, 1, 1, 1],
            halign="center",
            bold=True
        ))
        stats_padding.add_widget(stats_card)
        layout.add_widget(stats_padding)

        # 4. Navigation Menu
        menu_anchor = AnchorLayout(anchor_x='center', anchor_y='center', padding="20dp")
        
        button_box = MDBoxLayout(
            orientation='vertical', 
            spacing="15dp", 
            adaptive_height=True,
            size_hint_x=0.9
        )

        # --- UPDATED BUTTON DATA ---
        # Format: (Text, Icon, Screen Name, Background Color)
        menu_data = [
            ("MEDICAL FEED", "newspaper", "feed", [0.1, 0.4, 0.8, 1]),
            ("MED-FLASH CARDS", "cards-playing-outline", "flashcards", [0.8, 0.4, 0, 1]),
            ("AI ASSISTANT", "robot", "ai_chat", [0, 0.47, 0.45, 1])
        ]

        for text, icon, target, color in menu_data:
            btn = MDFillRoundFlatIconButton(
                text=text,
                icon=icon,
                size_hint_x=1,
                md_bg_color=color,
                # This ensures clicking 'flashcards' opens the correct screen
                on_release=lambda x, t=target: self.change_screen(t)
            )
            button_box.add_widget(btn)

        menu_anchor.add_widget(button_box)
        layout.add_widget(menu_anchor)

        self.add_widget(layout)

    def change_screen(self, screen_name):
        self.manager.current = screen_name