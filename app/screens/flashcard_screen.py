from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.toolbar import MDTopAppBar
from kivy.clock import Clock
from database import Database

class FlashcardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = Database()
        self.cards = []
        self.current_index = 0
        self.showing_answer = False

        # Main Layout
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # 1. Toolbar
        layout.add_widget(MDTopAppBar(
            title="Med-Flash Cards",
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))

        # 2. Main Content Area
        self.main_area = MDBoxLayout(padding="40dp", orientation='vertical', spacing="20dp")
        
        # The Flashcard Widget
        self.card_widget = MDCard(
            orientation='vertical',
            padding="20dp",
            size_hint=(1, 0.6),
            radius=[20,],
            elevation=3,
            md_bg_color=[1, 1, 1, 1],
            on_release=self.flip_card
        )
        
        self.card_text = MDLabel(
            text="No cards yet! Upload a PDF to generate some.",
            halign="center",
            font_style="H5",
            theme_text_color="Primary"
        )
        self.card_widget.add_widget(self.card_text)
        self.main_area.add_widget(self.card_widget)

        # 3. Navigation & Mastery Buttons
        nav_layout = MDBoxLayout(adaptive_height=True, spacing="20dp", pos_hint={"center_x": .5})
        
        # Left Arrow
        nav_layout.add_widget(MDIconButton(icon="chevron-left", on_release=self.prev_card))
        
        # Mastery Button
        self.mastered_btn = MDRaisedButton(
            text="GOT IT!", 
            md_bg_color=[0, 0.6, 0.3, 1],
            on_release=self.mark_as_mastered
        )
        nav_layout.add_widget(self.mastered_btn)
        
        # Right Arrow
        nav_layout.add_widget(MDIconButton(icon="chevron-right", on_release=self.next_card))
        
        self.main_area.add_widget(nav_layout)
        layout.add_widget(self.main_area)

        self.add_widget(layout)

    # --- THE MISSING METHODS START HERE ---

    def on_enter(self):
        """Refreshes the deck from the DB."""
        self.cards = self.db.get_user_flashcards(1)
        self.current_index = 0
        self.update_card_display()

    def update_card_display(self):
        if self.cards:
            question, answer, mastered = self.cards[self.current_index]
            self.card_text.text = question
            self.card_text.theme_text_color = "Primary"
            self.showing_answer = False
            if mastered:
                self.card_text.text += "\n\n(Already Mastered ✅)"
        else:
            self.card_text.text = "No cards found. Go to the Vault!"

    def flip_card(self, *args):
        if not self.cards: return
        question, answer, mastered = self.cards[self.current_index]
        if not self.showing_answer:
            self.card_text.text = f"ANSWER:\n\n{answer}"
            self.card_text.theme_text_color = "Secondary"
            self.showing_answer = True
        else:
            self.card_text.text = question
            self.card_text.theme_text_color = "Primary"
            self.showing_answer = False

    def mark_as_mastered(self, *args):
        if self.cards:
            question = self.cards[self.current_index][0]
            self.db.mark_card_mastered(question)
            self.card_text.text = "✅ Mastered! Moving to next..."
            Clock.schedule_once(lambda dt: self.next_card(), 0.8)

    def next_card(self, *args):
        if self.cards and self.current_index < len(self.cards) - 1:
            self.current_index += 1
            self.update_card_display()
        elif self.cards and self.current_index == len(self.cards) - 1:
            self.card_text.text = "End of deck! Great job."

    def prev_card(self, *args):
        if self.current_index > 0:
            self.current_index -= 1
            self.update_card_display()

    def go_back(self):
        self.manager.current = 'home'