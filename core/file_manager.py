import os

def setup_process_dirs(epub_path, base_dir="process"):
    """
    Sets up the directory structure for processing an EPUB.
    
    Structure:
    process/
        {epub_name}/
            audio/
            images/
            videos/
            
    Args:
        epub_path (str): Path to the EPUB file.
        base_dir (str): Base directory for processing (default: "process").
        
    Returns:
        dict: Paths to the created directories.
    """
    # Extract clean name from epub path
    epub_name = os.path.splitext(os.path.basename(epub_path))[0]
    
    # Define paths
    root_dir = os.path.join(base_dir, epub_name)
    dirs = {
        "root": root_dir,
        "audio": os.path.join(root_dir, "audio"),
        "images": os.path.join(root_dir, "images"),
        "videos": os.path.join(root_dir, "videos")
    }
    
    # Create directories
    for name, path in dirs.items():
        os.makedirs(path, exist_ok=True)
        print(f"Directory ready: {path}")
        
    return dirs

if __name__ == "__main__":
    print("File manager module loaded.")
