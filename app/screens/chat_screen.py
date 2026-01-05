import threading
from groq import Groq
from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivy.uix.scrollview import ScrollView
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDIconButton
from kivymd.uix.toolbar import MDTopAppBar

# --- 1. GROQ CONFIGURATION ---
# Get your key at https://console.groq.com/
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

# --- 2. THE CHAT BUBBLE ---
class ChatBubble(MDCard):
    def __init__(self, text, sender="user", **kwargs):
        super().__init__(**kwargs)
        self.padding = "12dp"
        self.radius = [15, 15, 15, 15]
        self.size_hint = (0.8, None)
        self.adaptive_height = True
        self.elevation = 1

        if sender == "user":
            self.md_bg_color = [0, 0.47, 0.45, 1] # Teal
            self.pos_hint = {"right": 1}
            color = [1, 1, 1, 1]
        else:
            self.md_bg_color = [0.92, 0.92, 0.95, 1] # Light Gray
            self.pos_hint = {"left": 1}
            color = [0, 0, 0, 1]

        self.add_widget(MDLabel(
            text=text, 
            theme_text_color="Custom", 
            text_color=color, 
            adaptive_height=True,
            font_style="Body1"
        ))

# --- 3. THE MAIN CHAT SCREEN ---
class AIChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[1, 1, 1, 1])

        # Toolbar with Clear Chat button
        toolbar = MDTopAppBar(title="El Medica AI")
        toolbar.left_action_items = [["arrow-left", lambda x: self.go_back()]]
        toolbar.right_action_items = [["delete-sweep", lambda x: self.clear_chat()]]
        layout.add_widget(toolbar)

        # Scrollable History
        self.scroll = ScrollView(do_scroll_x=False)
        self.chat_list = MDBoxLayout(
            orientation='vertical', 
            spacing="12dp", 
            padding="12dp", 
            size_hint_y=None
        )
        self.chat_list.bind(minimum_height=self.chat_list.setter('height'))
        self.scroll.add_widget(self.chat_list)
        layout.add_widget(self.scroll)

        # Bottom Input Area
        input_container = MDBoxLayout(
            orientation='horizontal', 
            padding="10dp", 
            spacing="8dp", 
            size_hint_y=None, 
            height="90dp",
            md_bg_color=[0.98, 0.98, 0.98, 1]
        )

        self.text_input = MDTextField(
            hint_text="Ask El Medica...",
            mode="round",
            multiline=False
        )
        self.text_input.bind(on_text_validate=self.send_message)
        
        send_btn = MDIconButton(
            icon="send",
            pos_hint={"center_y": .5},
            theme_text_color="Custom",
            text_color=[0, 0.47, 0.45, 1],
            on_release=self.send_message
        )

        input_container.add_widget(self.text_input)
        input_container.add_widget(send_btn)
        layout.add_widget(input_container)

        self.add_widget(layout)

    def send_message(self, *args):
        query = self.text_input.text.strip()
        if query:
            # Add User message
            self.chat_list.add_widget(ChatBubble(text=query, sender="user"))
            self.text_input.text = ""
            
            # Show "Thinking..." placeholder
            self.thinking_bubble = ChatBubble(text="Analyzing medical data...", sender="ai")
            self.chat_list.add_widget(self.thinking_bubble)
            
            # Start Groq Thread
            threading.Thread(target=self.get_groq_response, args=(query,)).start()
            Clock.schedule_once(self.scroll_to_bottom)

    def get_groq_response(self, query):
        try:
            # We use Llama 3.3 for high-speed medical reasoning
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are El Medica, a professional AI for medical students. Be concise and accurate."
                    },
                    {
                        "role": "user",
                        "content": query,
                    }
                ],
                model="llama-3.3-70b-versatile",
            )
            response = chat_completion.choices[0].message.content
            Clock.schedule_once(lambda dt: self.update_ui(response))
        except Exception as e:
            print(f"Groq Error: {e}")
            Clock.schedule_once(lambda dt: self.update_ui("Sorry, I encountered an error connecting to Groq."))

    def update_ui(self, text):
        # Swap placeholder for real response
        self.chat_list.remove_widget(self.thinking_bubble)
        self.chat_list.add_widget(ChatBubble(text=text, sender="ai"))
        self.scroll_to_bottom()

    def scroll_to_bottom(self, *args):
        self.scroll.scroll_y = 0

    def clear_chat(self):
        self.chat_list.clear_widgets()

    def go_back(self):
        self.manager.current = 'home'