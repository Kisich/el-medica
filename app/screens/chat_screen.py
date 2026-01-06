from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDIconButton, MDFillRoundFlatButton
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.label import MDLabel
from kivymd.uix.toolbar import MDTopAppBar
from kivy.clock import Clock
import os
from groq import Groq
from dotenv import load_dotenv
from database import Database

load_dotenv()

class AIChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Reverting to standard Groq setup
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.db = Database()
        
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # Header
        layout.add_widget(MDTopAppBar(
            title="AI Clinical Assistant",
            left_action_items=[["arrow-left", lambda x: self.go_back()]],
            right_action_items=[["delete-sweep", lambda x: self.clear_chat()]]
        ))

        # Chat History
        self.chat_list = MDBoxLayout(orientation='vertical', adaptive_height=True, padding="10dp", spacing="10dp")
        self.scroll_view = MDScrollView()
        self.scroll_view.add_widget(self.chat_list)
        layout.add_widget(self.scroll_view)

        # Flashcard Gen Button
        self.gen_btn = MDFillRoundFlatButton(
            text="GENERATE FLASHCARDS FROM THIS",
            pos_hint={"center_x": .5},
            on_release=self.generate_flashcards_logic,
            md_bg_color=[0.8, 0.4, 0, 1] 
        )
        layout.add_widget(self.gen_btn)

        # Input Area
        input_area = MDBoxLayout(adaptive_height=True, padding="10dp", spacing="10dp", md_bg_color=[1, 1, 1, 1])
        self.user_input = MDTextField(hint_text="Ask a clinical question...", mode="round")
        self.user_input.bind(on_text_validate=lambda x: self.get_ai_response())
        
        send_btn = MDIconButton(icon="send", on_release=lambda x: self.get_ai_response())
        
        input_area.add_widget(self.user_input)
        input_area.add_widget(send_btn)
        layout.add_widget(input_area)

        self.add_widget(layout)

    def add_message(self, text, sender="User"):
        msg_label = MDLabel(
            text=f"**{sender}**: {text}",
            adaptive_height=True,
            padding=["10dp", "10dp"],
            theme_text_color="Primary"
        )
        self.chat_list.add_widget(msg_label)
        Clock.schedule_once(lambda dt: setattr(self.scroll_view, 'scroll_y', 0), 0.1)

    def generate_flashcards_logic(self, *args):
        prompt = (
            "Based on the clinical content discussed, create 5 high-yield flashcards. "
            "Format exactly as:\nQ: [Question]\nA: [Answer]\nSeparate with '---'."
        )
        self.get_ai_response(external_text=prompt, is_flashcard_gen=True)

    def get_ai_response(self, external_text=None, is_flashcard_gen=False):
        query = external_text if external_text else self.user_input.text
        if not query: return

        display_label = "Generating Flashcards..." if is_flashcard_gen else query
        self.add_message(display_label, "User")
        self.user_input.text = ""

        try:
            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a professional medical tutor."},
                    {"role": "user", "content": query}
                ],
            )
            response = completion.choices[0].message.content
            
            if is_flashcard_gen:
                self.parse_and_save_flashcards(response)
                self.add_message("Flashcards saved to your deck! ✅", "AI")
            else:
                self.add_message(response, "AI")
                
        except Exception as e:
            self.add_message(f"Groq Error: {str(e)}", "AI")

    def parse_and_save_flashcards(self, text):
        cards = text.split("---")
        for card in cards:
            if "Q:" in card and "A:" in card:
                try:
                    parts = card.split("A:")
                    question = parts[0].replace("Q:", "").strip()
                    answer = parts[1].strip()
                    self.db.add_flashcard(1, question, answer)
                except:
                    continue

    def clear_chat(self):
        self.chat_list.clear_widgets()

    def go_back(self):
        self.manager.current = 'home'