from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.toolbar import MDTopAppBar
from kivy.clock import Clock
from kivy.app import App
from database import Database

class FlashcardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = Database()
        self.cards = []
        self.current_index = 0
        self.showing_answer = False

        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # Header
        layout.add_widget(MDTopAppBar(
            title="Flashcard Study",
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))

        # Main Study Area
        self.main_area = MDBoxLayout(padding="30dp", orientation='vertical', spacing="20dp")
        
        # The Flashcard Widget
        self.card_widget = MDCard(
            orientation='vertical', 
            padding="24dp", 
            size_hint=(1, 0.6),
            radius=[20,], 
            elevation=2, 
            ripple_behavior=True,
            on_release=self.flip_card # Tap to flip
        )
        
        self.card_text = MDLabel(
            text="Tap to start syncing...", 
            halign="center", 
            theme_text_color="Primary",
            font_style="H5"
        )
        self.card_widget.add_widget(self.card_text)
        self.main_area.add_widget(self.card_widget)

        # Navigation Controls
        nav_layout = MDBoxLayout(adaptive_height=True, spacing="15dp", pos_hint={"center_x": .5})
        
        nav_layout.add_widget(MDIconButton(icon="chevron-left", on_release=self.prev_card))
        
        self.mastered_btn = MDRaisedButton(
            text="MASTERED", 
            md_bg_color=[0, 0.6, 0.3, 1], 
            on_release=self.mark_as_mastered
        )
        nav_layout.add_widget(self.mastered_btn)
        
        nav_layout.add_widget(MDIconButton(icon="chevron-right", on_release=self.next_card))
        
        self.main_area.add_widget(nav_layout)
        
        # Progress Indicator
        self.progress_label = MDLabel(text="0/0", halign="center", theme_text_color="Hint")
        self.main_area.add_widget(self.progress_label)

        layout.add_widget(self.main_area)
        self.add_widget(layout)

    def on_pre_enter(self):
        """Triggers every time user switches to this screen."""
        self.card_text.text = "Syncing with Vault..."
        # Small delay to allow the database write from AI Chat to finish
        Clock.schedule_once(self.load_cards, 0.5)

    def load_cards(self, dt):
        active_user_id = App.get_running_app().user_id
        # Assuming your database method is get_flashcards
        self.cards = self.db.get_flashcards(active_user_id)
        self.current_index = 0
        self.update_card_display()

    def update_card_display(self):
        if self.cards:
            card = self.cards[self.current_index]
            # Use dictionary keys because Supabase returns objects
            self.card_text.text = card.get('question', 'No Question')
            self.progress_label.text = f"Card {self.current_index + 1} of {len(self.cards)}"
            
            # Visual feedback if already mastered
            if card.get('is_mastered', False):
                self.card_widget.md_bg_color = [0.85, 0.95, 0.85, 1]
            else:
                self.card_widget.md_bg_color = [1, 1, 1, 1]
            
            self.showing_answer = False
        else:
            self.card_text.text = "No cards found.\nUpload a PDF in the Vault to generate some!"
            self.progress_label.text = "0/0"

    def flip_card(self, *args):
        if not self.cards: return
        card = self.cards[self.current_index]
        
        if not self.showing_answer:
            self.card_text.text = f"[ANSWER]\n\n{card.get('answer', 'No Answer')}"
            self.card_text.theme_text_color = "Secondary"
            self.showing_answer = True
        else:
            self.card_text.text = card.get('question', 'No Question')
            self.card_text.theme_text_color = "Primary"
            self.showing_answer = False

    def mark_as_mastered(self, *args):
        if self.cards:
            card_id = self.cards[self.current_index].get('id')
            # Assuming you have this method in database.py
            self.db.mark_card_mastered(card_id) 
            
            self.card_text.text = "✅ Mastery Saved!"
            # Move to next card after a brief moment
            Clock.schedule_once(lambda dt: self.next_card(), 0.8)

    def next_card(self, *args):
        if self.cards and self.current_index < len(self.cards) - 1:
            self.current_index += 1
            self.update_card_display()

    def prev_card(self, *args):
        if self.current_index > 0:
            self.current_index -= 1
            self.update_card_display()

    def go_back(self):
        self.manager.current = 'home'