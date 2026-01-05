from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

class ContentViewerScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        self.title_label = Label(text="", font_size=24, size_hint_y=0.1, bold=True)
        
        # Scrollable area for long medical text
        scroll = ScrollView(size_hint_y=0.8)
        self.content_label = Label(text="", halign='left', valign='top', size_hint_y=None)
        self.content_label.bind(texture_size=self.content_label.setter('size'))
        scroll.add_widget(self.content_label)
        
        back_btn = Button(text="Back to Feed", size_hint_y=0.1)
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'feed'))
        
        self.layout.add_widget(self.title_label)
        self.layout.add_widget(scroll)
        self.layout.add_widget(back_btn)
        self.add_widget(self.layout)

    def update_content(self, title, content):
        self.title_label.text = title
        self.content_label.text = content