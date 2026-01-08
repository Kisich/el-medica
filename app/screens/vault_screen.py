import threading
import fitz  # PyMuPDF
from kivy.uix.screenmanager import Screen
from kivy.app import App
from kivy.clock import Clock
from plyer import filechooser

class VaultScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = App.get_running_app()

    def on_enter(self):
        """Refresh stats every time the user opens the Vault"""
        self.update_stats()

    def update_stats(self):
        """Fetches counts from DB and updates the UI safely"""
        if not self.app.db or not self.app.user_id:
            return

        # Run DB calls in a thread so the UI doesn't lag while opening
        threading.Thread(target=self._fetch_stats_thread, daemon=True).start()

    def _fetch_stats_thread(self):
        m_count = self.app.db.get_mastered_count(self.app.user_id)
        t_count = self.app.db.get_total_cards(self.app.user_id)
        
        # Switch back to Main Thread to update labels
        Clock.schedule_once(lambda dt: self._apply_stats_to_ui(m_count, t_count), 0)

    def _apply_stats_to_ui(self, mastered, total):
        # Using getattr to prevent crashes if IDs are missing from your KV
        if 'mastered_label' in self.ids:
            self.ids.mastered_label.text = str(mastered)
        if 'total_label' in self.ids:
            self.ids.total_label.text = str(total)

    def open_file_picker(self):
        filechooser.open_file(
            title="Select Medical PDF",
            filters=[("PDF Files", "*.pdf")],
            on_selection=self._on_file_selected
        )

    def _on_file_selected(self, selection):
        if not selection:
            return
        
        file_path = selection[0]
        chat_screen = self.manager.get_screen('ai_chat')
        self.manager.current = 'ai_chat'
        
        threading.Thread(
            target=self._process_pdf_thread, 
            args=(file_path, chat_screen), 
            daemon=True
        ).start()

    def _process_pdf_thread(self, path, chat_screen):
        try:
            Clock.schedule_once(lambda dt: chat_screen.add_chat_bubble("Reading PDF... 📄", False), 0)
            
            text = ""
            with fitz.open(path) as doc:
                for page in doc:
                    text += page.get_text()
            
            if not text.strip():
                raise ValueError("PDF is empty or OCR is required.")

            Clock.schedule_once(lambda dt: chat_screen.analyze_pdf_flow(text), 0)

        except Exception as e:
            error_msg = f"Extraction Failed: {str(e)}"
            Clock.schedule_once(lambda dt: chat_screen.add_chat_bubble(error_msg, False), 0)