from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.list import MDList, TwoLineIconListItem, IconLeftWidget
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.toolbar import MDTopAppBar
import webbrowser

class ResourcesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        # 1. Toolbar
        layout.add_widget(MDTopAppBar(
            title="Medical Resources",
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))

        # 2. List Area
        scroll = MDScrollView()
        self.resource_list = MDList()
        
        # --- SPECIAL AI CASE ITEM ---
        ai_case = TwoLineIconListItem(
            text="AI Clinical Case of the Day",
            secondary_text="Test your diagnostic skills with a new case",
            on_release=lambda x: self.go_to_ai_case()
        )
        ai_case.add_widget(IconLeftWidget(icon="auto-fix", theme_text_color="Custom", text_color=[0, 0.47, 0.45, 1]))
        self.resource_list.add_widget(ai_case)

        # --- EXTERNAL RESOURCES ---
        links = [
            ("PubMed Central", "Free biomedical research database", "database-search", "https://www.ncbi.nlm.nih.gov/pmc/"),
            ("Medscape News", "Clinical news and medical perspectives", "newspaper-variant", "https://www.medscape.com/today"),
            ("The Lancet", "Peer-reviewed medical journal", "book-open-variant", "https://www.thelancet.com/"),
            ("Radiopaedia", "Radiology cases and encyclopedia", "radiology", "https://radiopaedia.org/"),
        ]

        for title, sub, icon, url in links:
            item = TwoLineIconListItem(
                text=title,
                secondary_text=sub,
                on_release=lambda x, u=url: webbrowser.open(u)
            )
            item.add_widget(IconLeftWidget(icon=icon))
            self.resource_list.add_widget(item)

        scroll.add_widget(self.resource_list)
        layout.add_widget(scroll)
        self.add_widget(layout)

    def go_to_ai_case(self):
        chat_screen = self.manager.get_screen('ai_chat')
        self.manager.current = 'ai_chat'
        prompt = "Generate a challenging clinical case study. Provide patient history and symptoms, then wait for me to suggest a diagnosis."
        chat_screen.get_ai_response(external_text=prompt)

    def go_back(self):
        self.manager.current = 'home'