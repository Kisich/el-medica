from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDIconButton
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivy.clock import Clock
from kivy.app import App
from kivy.metrics import dp

class ChatBubble(MDCard):
    def __init__(self, text, is_user, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(12)
        self.adaptive_height = True
        self.size_hint_x = 0.75
        self.elevation = 1
        self.md_bg_color = [0.86, 0.97, 0.77, 1] if is_user else [1, 1, 1, 1]
        self.radius = [dp(15), dp(15), (dp(2) if is_user else dp(15)), (dp(15) if is_user else dp(2))]
        self.pos_hint = {'right': 0.98} if is_user else {'left': 0.02}

        self.label = MDLabel(
            text=text,
            adaptive_height=True,
            font_style="Body1"
        )
        self.add_widget(self.label)

class AIChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = App.get_running_app()
        
        # Main Layout
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # 1. Header
        layout.add_widget(MDTopAppBar(
            title="Clinical Assistant",
            left_action_items=[["arrow-left", lambda x: self.go_back()]],
            elevation=2
        ))

        # 2. Scrollable Chat Area
        self.scroll = MDScrollView()
        self.chat_list = MDBoxLayout(
            orientation='vertical', 
            adaptive_height=True, 
            padding=dp(15), 
            spacing=dp(15)
        )
        self.scroll.add_widget(self.chat_list)
        layout.add_widget(self.scroll)

        # 3. Input Area
        input_box = MDBoxLayout(adaptive_height=True, padding=dp(10), spacing=dp(10), md_bg_color=[1,1,1,1])
        self.user_input = MDTextField(hint_text="Ask medicine...", mode="round")
        send_btn = MDIconButton(icon="send", on_release=lambda x: self.send_message())
        
        input_box.add_widget(self.user_input)
        input_box.add_widget(send_btn)
        layout.add_widget(input_box)

        self.add_widget(layout)

    def go_back(self):
        self.manager.current = 'home'

    def send_message(self):
        text = self.user_input.text.strip()
        if not text: return
        self.add_chat_bubble(text, True)
        self.user_input.text = ""
        # Simulate AI response
        Clock.schedule_once(lambda dt: self.add_chat_bubble("AI is analyzing...", False), 0.5)

    def add_chat_bubble(self, text, is_user):
        bubble = ChatBubble(text=text, is_user=is_user)
        self.chat_list.add_widget(bubble)
        Clock.schedule_once(lambda dt: self.scroll_to_bottom(), 0.1)
        return bubble

    def scroll_to_bottom(self):
        self.scroll.scroll_y = 0

    def analyze_pdf_flow(self, text):
        """Called from VaultScreen"""
        self.add_chat_bubble("Document Received. Analyzing...", False)
        # Logic for AI calls goes here...