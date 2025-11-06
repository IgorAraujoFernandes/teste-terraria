import subprocess
import os
import datetime
import sys
import time
from pathlib import Path
    
home_dir = Path.home()

save_dir = home_dir / "OneDrive" / "Documents" / "My Games" / "Terraria" / "Worlds"

if not save_dir.is_dir():
    save_dir = home_dir / "OneDrive" / "Documentos" / "My Games" / "Terraria" / "Worlds"

git_repo = input("cole o link do repositorio git que sera usado:")

print(save_dir)

world_valid = False

while(world_valid == False):

    world_name_input = input("Digite o nome do mundo:")

    world_file_path = save_dir / (world_name_input + ".wld")
    print(world_file_path)
    
    if world_file_path.is_file():
        print(f"existe")
        world_valid = True
    else:
        print("nao existe")

save_dir_git = save_dir / ".git"

if (save_dir_git.is_dir() == False):
    subprocess.run(["git", "init"], cwd=save_dir, check=True, capture_output=True)
    subprocess.run(["git", "remote", "add", "origin", git_repo],cwd=save_dir, check=True, capture_output=True)


timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
commit_message = f"Backup manual de '{world_name_input}' em {timestamp}"

subprocess.run(["git", "add", (world_name_input + ".wld")], cwd=save_dir, check=True, capture_output=True)
subprocess.run(["git", "commit", "-m", commit_message], cwd=save_dir, check=True, capture_output=True)
subprocess.run(["git", "push", "origin", "main", "--force"], cwd=save_dir, check=True, capture_output=True)

        



