import os

def list_files(startpath):
    print(f"\n📂 PROJECT STRUCTURE: {os.path.basename(os.getcwd())}")
    for root, dirs, files in os.walk(startpath):
        # Skip virtual environments and git folders
        if 'venv' in dirs: dirs.remove('venv')
        if '.git' in dirs: dirs.remove('.git')
        if '__pycache__' in dirs: dirs.remove('__pycache__')

        level = root.replace(startpath, '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f"{indent}【{os.path.basename(root)}/】")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f"{subindent}📄 {f}")

if __name__ == "__main__":
    # Get the directory where this script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    list_files(current_dir)