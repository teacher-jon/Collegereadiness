import os
import glob
import subprocess

def main():
    source_dir = "/Users/jtragash/Downloads/Transition Coaching/Worksheets & Tools"
    dest_dir = "/Users/jtragash/Downloads/Transition Coaching/Website/worksheets"
    password = "tcoaching2026"
    
    target_dirs = ["Digital", "Digital_Domestic"]
    count = 0
    
    for d in target_dirs:
        # Create corresponding destination folder if it doesn't exist
        os.makedirs(os.path.join(dest_dir, d), exist_ok=True)
        
        html_files = glob.glob(os.path.join(source_dir, d, "*.html"))
        
        for filepath in html_files:
            filename = os.path.basename(filepath)
            out_path = os.path.join(dest_dir, d, filename)
            
            # Using the local staticrypt installation with --yes to avoid prompts
            cmd = [
                "npx", "--yes", "staticrypt", 
                filepath, 
                "-p", password,
                "--short",
                "-o", out_path,
                "--template-title", f"Locked: {filename.replace('.html', '').replace('_', ' ')}",
                "--template-instructions", "Enter the master client password to unlock this coaching worksheet.",
                "--template-button", "Unlock Worksheet",
                "--template-color-primary", "#1A365D" # Our Sapphire Blue
            ]
            
            print(f"Encrypting {filename}...")
            result = subprocess.run(cmd, cwd="/Users/jtragash/Downloads/Transition Coaching/Website", capture_output=True, text=True)
            
            if result.returncode == 0:
                count += 1
            else:
                print(f"Error encrypting {filename}: {result.stderr}")

    print(f"\nSuccessfully encrypted {count} worksheets to {dest_dir}")

if __name__ == "__main__":
    main()
