
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="Manage users, projects and tasks from the command line"
    )
    parser.add_argument("--version", action="version", version="1.0.0")
    args = parser.parse_args()
    print("CLI setup complete. Ready to build.")

if __name__ == "__main__":
    main()