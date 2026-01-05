from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.button import MDIconButton
from kivymd.uix.toolbar import MDTopAppBar
from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.properties import StringProperty, ObjectProperty

# --- THE CARD DESIGN ---
class MedicalCard(MDCard):
    title = StringProperty("")
    subtitle = StringProperty("")
    icon = StringProperty("medical-bag") 
    callback = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.padding = "16dp"
        self.spacing = "12dp" # Adds space between icon and text
        self.size_hint_y = None
        self.height = "100dp"
        self.elevation = 1
        self.radius = [12,]
        self.ripple_behavior = True
        
        # 1. Icon on the left
        self.icon_widget = MDIconButton(
            icon=self.icon,
            theme_text_color="Primary",
            pos_hint={"center_y": .5}
        )
        
        # 2. Container for text
        text_container = MDBoxLayout(orientation="vertical", spacing="2dp", pos_hint={"center_y": .5})
        
        self.title_label = MDLabel(
            font_style="H6", 
            bold=True, 
            theme_text_color="Primary",
            adaptive_height=True
        )
        self.subtitle_label = MDLabel(
            font_style="Body2", 
            theme_text_color="Secondary",
            adaptive_height=True
        )
        
        text_container.add_widget(self.title_label)
        text_container.add_widget(self.subtitle_label)
        
        self.add_widget(self.icon_widget)
        self.add_widget(text_container)

    # Hooks to update visuals when data changes
    def on_icon(self, instance, value):
        self.icon_widget.icon = value

    def on_title(self, instance, value):
        self.title_label.text = value

    def on_subtitle(self, instance, value):
        self.subtitle_label.text = value

    def on_release(self):
        if self.callback:
            self.callback()

# --- THE SCREEN ---
class FeedScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.95, 0.95, 1])

        toolbar = MDTopAppBar(title="Medical Feed")
        toolbar.left_action_items = [["arrow-left", lambda x: self.go_back()]]
        layout.add_widget(toolbar)

        # Ensure this block is indented exactly like the 'toolbar' line above
        self.feed_data = [
            {
                'title': 'Cardiology: Heart Failure',
                'subtitle': 'Clinical signs and management...',
                'icon': 'heart-pulse',
                'callback': lambda: self.open_article('Cardiology', 'Content here...')
            },
            {
                'title': 'Neurology: Acute Stroke',
                'subtitle': 'Emergency protocol and imaging...',
                'icon': 'brain',
                'callback': lambda: self.open_article('Neurology', 'Content here...')
            },
            {
                'title': 'Pediatrics: Growth Charts',
                'subtitle': 'Interpreting WHO standards...',
                'icon': 'baby-face-outline',
                'callback': lambda: self.open_article('Pediatrics', 'Content here...')
            }
        ]
        
        # ... rest of your code (RecycleView, etc) ...
        rv = RecycleView()
        rv_layout = RecycleBoxLayout(
            default_size=(None, 110),
            default_size_hint=(1, None),
            size_hint_y=None,
            orientation='vertical',
            padding="12dp",
            spacing="12dp"
        )
        rv_layout.bind(minimum_height=rv_layout.setter('height'))
        
        rv.add_widget(rv_layout)
        rv.viewclass = 'MedicalCard'
        rv.data = self.feed_data
        
        layout.add_widget(rv)
        self.add_widget(layout)

    def open_article(self, title, content):
        content_screen = self.manager.get_screen('content_viewer')
        content_screen.update_content(title, content)
        self.manager.current = 'content_viewer'

    def go_back(self):
        self.manager.current = 'home'