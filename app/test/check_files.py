import os

print("--- EL MEDICA FILE CHECKER ---")
current_dir = os.getcwd()
print(f"Current Directory: {current_dir}")

screens_path = os.path.join(current_dir, "screens")

if os.path.exists(screens_path):
    print("\n✅ 'screens' folder found!")
    files = os.listdir(screens_path)
    print(f"Files inside 'screens': {files}")
    
    if "flashcard_screen.py" in files:
        print("✅ 'flashcard_screen.py' exists.")
    else:
        print("❌ 'flashcard_screen.py' IS MISSING or renamed.")
        
    if "__init__.py" in files:
        print("✅ '__init__.py' exists.")
    else:
        print("❌ '__init__.py' is missing (Python needs this to import screens).")
else:
    print("\n❌ 'screens' folder NOT FOUND in this directory.")