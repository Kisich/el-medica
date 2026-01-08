from database import Database
from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFillRoundFlatButton, MDFlatButton
from kivymd.uix.label import MDLabel
from kivy.metrics import dp
from kivy.app import App


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = Database()
        
        # Main Layout
        layout = MDBoxLayout(
            orientation='vertical',
            padding=dp(30),
            spacing=dp(15),
            md_bg_color=[0.95, 0.96, 0.97, 1]
        )

        # 1. Header Branding
        layout.add_widget(MDLabel(
            text="EL MEDICA",
            halign="center",
            font_style="H4",
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(60)
        ))

        layout.add_widget(MDLabel(
            text="Cloud-Synced Medical Study Tool",
            halign="center",
            font_style="Caption",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(20)
        ))

        # 2. Input Fields
        self.email_input = MDTextField(
            hint_text="Email Address",
            icon_left="email",
            mode="fill"
        )
        self.pw_input = MDTextField(
            hint_text="Password",
            icon_left="lock",
            password=True,
            mode="fill"
        )
        layout.add_widget(self.email_input)
        layout.add_widget(self.pw_input)

        # 3. Status Message Area
        self.status_label = MDLabel(
            text="Enter details to Login or Register",
            halign="center",
            font_style="Caption",
            theme_text_color="Hint",
            adaptive_height=True
        )
        layout.add_widget(self.status_label)

        # 4. Action Buttons (Stacked for clarity)
        button_container = MDBoxLayout(
            orientation='vertical',
            spacing=dp(12),
            adaptive_height=True
        )

        # LOGIN BUTTON (Primary Action)
        self.login_btn = MDFillRoundFlatButton(
            text="SIGN IN",
            pos_hint={"center_x": .5},
            size_hint_x=1,
            on_release=self.process_auth
        )

        # SIGN UP BUTTON (Secondary Action - now very visible)
        self.signup_btn = MDFillRoundFlatButton(
            text="CREATE NEW ACCOUNT",
            pos_hint={"center_x": .5},
            size_hint_x=1,
            md_bg_color=[0.3, 0.3, 0.3, 1], # Dark grey to distinguish from Login
            on_release=self.process_signup
        )

        button_container.add_widget(self.login_btn)
        button_container.add_widget(self.signup_btn)
        layout.add_widget(button_container)

        # 5. Footer Spacer
        layout.add_widget(MDBoxLayout()) 

        self.add_widget(layout)

    def process_auth(self, *args):
        
        email = self.email_input.text.strip()
        pw = self.pw_input.text.strip()
        user = self.db.validate_user(email, pw)
        
        if user:
            from kivy.app import App
            App.get_running_app().user_id = user.id 
            self.manager.current = 'home'
        else:
            # CHANGE THIS LINE from error_label to status_label
            self.status_label.theme_text_color = "Error"
            self.status_label.text = "Invalid Login. Check email/password."

    def process_signup(self, *args):
        email = self.email_input.text.strip()
        pw = self.pw_input.text.strip()

        if not email or len(pw) < 6:
            self.show_error("Email required & Password (min 6 chars)")
            return

        self.status_label.text = "Creating account..."
        success, message = self.db.register_user(email, pw)
        
        if success:
            self.status_label.theme_text_color = "Primary"
            self.status_label.text = "Account Created! You can now Sign In."
        else:
            self.show_error(message)

    def show_error(self, text):
        self.status_label.theme_text_color = "Error"
        self.status_label.text = text