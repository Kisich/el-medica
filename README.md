# EL MEDICA 🏥
**A High-Yield Medical Learning & Clinical Decision Support App**

EL MEDICA is a mobile-first application designed for medical students and healthcare professionals (like Kelvin). It combines active recall study tools with AI-driven clinical insights to bridge the gap between textbook knowledge and bedside practice.



## ✨ Key Features

* **📰 Medical Feed:** Stay updated with curated clinical cases and the latest medical breakthroughs.
* **🧠 Med-Flash Cards:** Master complex clinical concepts using a high-yield, active-recall flashcard system with integrated progress tracking.
* **🤖 AI Clinical Assistant:** (In Development) A Groq-powered AI assistant to help explain complex pathologies and treatment guidelines in real-time.
* **📱 Modern UI:** Built with KivyMD for a sleek, responsive, and "Medical Teal" themed experience.

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Framework:** [Kivy](https://kivy.org/) & [KivyMD](https://kivymd.readthedocs.io/)
- **Architecture:** Modular Screen Management (Separate screen logic for scalability)
- **AI Integration:** Groq Cloud API (Llama 3)

## 📂 Project Structure

```text
el-medica/
├── main.py                # App entry point & ScreenManager
├── screens/               # Screen modules folder
│   ├── __init__.py        # Makes 'screens' a Python package
│   ├── home_screen.py     # Main dashboard & navigation
│   ├── feed_screen.py     # Medical news & case cards
│   ├── flashcard_screen.py# Active recall study module
│   ├── chat_screen.py     # AI Assistant interface
│   └── content_screen.py  # Full-screen article/case viewer
└── requirements.txt       # Project dependencies
