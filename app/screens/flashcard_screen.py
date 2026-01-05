from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton, MDIconButton, MDFillRoundFlatButton
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.progressbar import MDProgressBar
from kivy.uix.anchorlayout import AnchorLayout

class FlashcardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.index = 0
        
        # Clinical High-Yield Deck
        self.deck = [
            {
                "q": "What is the classic triad of Normal Pressure Hydrocephalus?",
                "a": "1. Gait Ataxia\n2. Urinary Incontinence\n3. Dementia\n(Wet, Wobbly, and Wacky)",
                "dept": "Neurology"
            },
            {
                "q": "What is the first-line drug for Absence Seizures?",
                "a": "Ethosuximide.",
                "dept": "Pharmacology"
            },
            {
                "q": "What does the 'S4' heart sound usually indicate?",
                "a": "Stiff ventricles (often seen in Left Ventricular Hypertrophy).",
                "dept": "Cardiology"
            }
        ]

        # Base Layout
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.96, 0.97, 0.98, 1])

        # 1. Header
        layout.add_widget(MDTopAppBar(
            title="Med-Flash Study",
            elevation=2,
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))

        # 2. Progress Indicator
        progress_container = MDBoxLayout(orientation='vertical', padding="20dp", adaptive_height=True)
        self.progress_bar = MDProgressBar(value=0, max=100)
        progress_container.add_widget(self.progress_bar)
        layout.add_widget(progress_container)

        # 3. Flashcard Display
        anchor = AnchorLayout(anchor_x='center', anchor_y='center', padding="20dp")
        
        self.card = MDCard(
            orientation='vertical',
            padding="24dp",
            spacing="15dp",
            size_hint=(0.9, 0.65),
            radius=[20, 20, 20, 20],
            elevation=3,
            md_bg_color=[1, 1, 1, 1]
        )

        # Department Tag
        self.dept_label = MDLabel(
            text=self.deck[self.index]["dept"].upper(),
            font_style="Overline",
            theme_text_color="Secondary",
            halign="center"
        )
        self.card.add_widget(self.dept_label)

        # Main Question/Answer Text
        self.content_label = MDLabel(
            text=self.deck[self.index]["q"],
            halign="center",
            font_style="H5",
            theme_text_color="Primary"
        )
        self.card.add_widget(self.content_label)

        # Reveal Button
        self.reveal_btn = MDFillRoundFlatButton(
            text="FLIP CARD",
            pos_hint={"center_x": .5},
            on_release=self.flip_card
        )
        self.card.add_widget(self.reveal_btn)

        anchor.add_widget(self.card)
        layout.add_widget(anchor)

        # 4. Success Buttons (Hidden until flipped)
        self.success_box = MDBoxLayout(
            adaptive_height=True, 
            padding="30dp", 
            spacing="20dp",
            opacity=0 # Hidden at start
        )
        self.success_box.add_widget(MDFillRoundFlatButton(
            text="RETRY", md_bg_color=[0.8, 0.2, 0.2, 1], 
            size_hint_x=0.5, on_release=self.next_card
        ))
        self.success_box.add_widget(MDFillRoundFlatButton(
            text="GOT IT", md_bg_color=[0, 0.5, 0.3, 1], 
            size_hint_x=0.5, on_release=self.next_card
        ))
        layout.add_widget(self.success_box)

        self.add_widget(layout)
        self.update_ui()

    def flip_card(self, *args):
        self.content_label.text = f"[b]ANSWER:[/b]\n\n{self.deck[self.index]['a']}"
        self.content_label.markup = True
        self.reveal_btn.disabled = True
        self.reveal_btn.opacity = 0
        self.success_box.opacity = 1

    def next_card(self, *args):
        self.index = (self.index + 1) % len(self.deck)
        self.update_ui()

    def update_ui(self):
        # Reset card appearance
        self.content_label.text = self.deck[self.index]["q"]
        self.content_label.markup = False
        self.dept_label.text = self.deck[self.index]["dept"].upper()
        
        # Reset buttons
        self.reveal_btn.disabled = False
        self.reveal_btn.opacity = 1
        self.success_box.opacity = 0
        
        # Update Progress Bar
        self.progress_bar.value = ((self.index + 1) / len(self.deck)) * 100

    def go_back(self):
        self.manager.current = 'home'