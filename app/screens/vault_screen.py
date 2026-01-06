from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.list import MDList, OneLineIconListItem, IconLeftWidget
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.filemanager import MDFileManager
from kivymd.uix.toolbar import MDTopAppBar
import os
import PyPDF2

class VaultScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.file_manager = MDFileManager(
            exit_manager=self.exit_manager,
            select_path=self.select_path,
            preview=False
        )

        layout = MDBoxLayout(orientation='vertical', md_bg_color=[0.95, 0.96, 0.97, 1])

        layout.add_widget(MDTopAppBar(
            title="Medical PDF Vault",
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))

        upload_box = MDBoxLayout(padding="20dp", adaptive_height=True)
        upload_box.add_widget(MDRaisedButton(
            text="UPLOAD LECTURE NOTES (PDF)",
            pos_hint={"center_x": .5},
            on_release=self.open_file_manager
        ))
        layout.add_widget(upload_box)

        self.doc_list = MDList()
        scroll = MDScrollView()
        scroll.add_widget(self.doc_list)
        layout.add_widget(scroll)

        self.add_widget(layout)

    def open_file_manager(self, *args):
        path = os.path.expanduser("~") # Starts at home directory
        self.file_manager.show(path)

    def select_path(self, path):
        self.exit_manager()
        if path.endswith(".pdf"):
            file_name = os.path.basename(path)
            
            # Extract text from the PDF
            content = self.extract_text_from_pdf(path)
            
            # Create list item and link it to the study function
            item = OneLineIconListItem(
                text=file_name,
                on_release=lambda x, c=content: self.study_document(c)
            )
            item.add_widget(IconLeftWidget(icon="file-pdf-box"))
            self.doc_list.add_widget(item)
        else:
            print("Please select a PDF!")

    def extract_text_from_pdf(self, path):
        try:
            with open(path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                # Extract first 5 pages to keep context window safe
                text = " ".join([page.extract_text() for page in reader.pages[:5]])
                return text
        except Exception as e:
            return f"Could not read PDF: {str(e)}"

    def study_document(self, content):
        """Passes context to AI and switches screen."""
        chat_screen = self.manager.get_screen('ai_chat')
        
        # Build a prompt that tells the AI it is looking at a PDF
        full_prompt = f"Please summarize the following medical lecture notes:\n\n{content}"
        
        # Switch screen
        self.manager.current = 'ai_chat'
        
        # Trigger the AI response immediately
        chat_screen.get_ai_response(external_text=full_prompt)

    def exit_manager(self, *args):
        self.file_manager.close()

    def go_back(self):
        self.manager.current = 'home'