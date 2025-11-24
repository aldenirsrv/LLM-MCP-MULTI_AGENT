import os
# 1 -  python3.11 -m venv .venv
# 2 - python3 generate_structure.py
# 3 - ✅ Folder structure generated with __init__.py files

# -------------------------------
# ✅ Repository folder structure
# -------------------------------

DIRECTORIES = [
    "src",
    "src/domain",
    "src/domain/entities",
    "src/domain/services",
    "src/domain/exceptions",
    "src/presentation"
    "src/presentation/error_handlers"
    "src/application",
    "src/application/interfaces",
    "src/application/use_cases",
    "src/application/exceptions",
    "src/infrastructure",
    "src/infrastructure/slack",
    "src/infrastructure/persistence",
    "src/infrastructure/external",
    "src/infrastructure/config",
    "src/infrastructure/logging",
    "src/infrastructure/exceptions",
    "src/routers",
    "src/agent",
    "src/agent/nodes",
    "src/tools",
    "tests",
]


def create_dirs_and_inits():
    for directory in DIRECTORIES:
        os.makedirs(directory, exist_ok=True)

        # Path to __init__.py inside this directory
        init_path = os.path.join(directory, "__init__.py")

        # Create an empty __init__.py if it does not exist
        if not os.path.exists(init_path):
            with open(init_path, "w") as f:
                f.write("")  # Empty file, acts as module initializer

    print("✅ Folder structure generated with __init__.py files")


if __name__ == "__main__":
    create_dirs_and_inits()