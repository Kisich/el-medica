from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFillRoundFlatButton, MDFlatButton
from kivymd.uix.card import MDCard
from database import Database  # This connects to your database.py logic

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = Database()
        self.mode = "login"

        # Main background container
        layout = MDBoxLayout(orientation='vertical', padding="20dp", spacing="30dp", md_bg_color=[0.95, 0.96, 0.97, 1])

        # App Brand/Logo Area
        brand_box = MDBoxLayout(orientation='vertical', adaptive_height=True, spacing="10dp")
        brand_box.add_widget(MDLabel(
            text="EL MEDICA", 
            font_style="H4", 
            halign="center", 
            bold=True, 
            theme_text_color="Primary"
        ))
        brand_box.add_widget(MDLabel(
            text="Your AI Clinical Companion", 
            font_style="Caption", 
            halign="center", 
            theme_text_color="Secondary"
        ))
        layout.add_widget(brand_box)

        # The Login/Signup Card
        self.card = MDCard(
            orientation='vertical',
            padding="24dp",
            spacing="15dp",
            adaptive_height=True,
            pos_hint={"center_x": .5},
            radius=[20, 20, 20, 20],
            elevation=2,
            md_bg_color=[1, 1, 1, 1]
        )

        self.title = MDLabel(text="Sign In", font_style="H6", halign="center", bold=True)
        self.card.add_widget(self.title)

        # Input Fields
        self.username = MDTextField(hint_text="Username", icon_right="account", mode="round")
        self.password = MDTextField(hint_text="Password", icon_right="key", password=True, mode="round")
        
        self.card.add_widget(self.username)
        self.card.add_widget(self.password)

        # Action Button
        self.submit_btn = MDFillRoundFlatButton(
            text="LOG IN", 
            pos_hint={"center_x": .5}, 
            size_hint_x=1,
            on_release=self.process_auth
        )
        self.card.add_widget(self.submit_btn)

        # Toggle Button
        self.toggle_btn = MDFlatButton(
            text="New here? Create an account",
            pos_hint={"center_x": .5},
            on_release=self.switch_mode
        )
        self.card.add_widget(self.toggle_btn)

        layout.add_widget(self.card)
        
        # Spacer for bottom
        layout.add_widget(MDBoxLayout()) 

        self.add_widget(layout)

    def switch_mode(self, *args):
        if self.mode == "login":
            self.mode = "signup"
            self.title.text = "Create Account"
            self.submit_btn.text = "REGISTER"
            self.toggle_btn.text = "Already have an account? Login"
        else:
            self.mode = "login"
            self.title.text = "Sign In"
            self.submit_btn.text = "LOG IN"
            self.toggle_btn.text = "New here? Create an account"

    def process_auth(self, *args):
        user = self.username.text.strip()
        pw = self.password.text.strip()

        print(f"--- Attempting {self.mode} ---")
        print(f"User: {user} | Pass: {pw}")

        if not user or not pw:
            print("Error: Fields are empty")
            return

        if self.mode == "signup":
            success = self.db.register_user(user, pw, user)
            print(f"Registration Success: {success}")
            if success:
                self.switch_mode()
                self.username.text = ""
                self.password.text = ""
        else:
            auth_user = self.db.validate_user(user, pw)
            print(f"Database Result: {auth_user}") # Should show (id, name)
            
            if auth_user:
                print("Login successful! Changing screen...")
                home = self.manager.get_screen('home')
                home.update_welcome_text(user)
                self.manager.current = 'home'
            else:
                print("Login failed: Invalid username or password")