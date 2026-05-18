import os
from epub_parser.parser import extract_chapters, split_text, parse_range
from media_generator.tts import generate_audio_sync
from media_generator.video import create_video
from core.image_gen import create_player_image
from core.file_manager import setup_process_dirs

def main():
    print("=========================================")
    print("       EPUB to Video Converter V2        ")
    print("=========================================")
    
    # 1. Ask for EPUB path
    epub_path = input("Enter EPUB or TXT file path: ").strip()
    if not os.path.exists(epub_path):
        print(f"File not found: {epub_path}")
        return
        
    # Setup directories based on file name
    paths = setup_process_dirs(epub_path)
    epub_name = os.path.splitext(os.path.basename(epub_path))[0]
    
    # 2. Read content
    if epub_path.endswith('.txt'):
        print(f"Reading Text file...")
        try:
            with open(epub_path, 'r', encoding='utf-8') as f:
                chapters = [f.read()]
        except Exception as e:
            print(f"Error reading text file: {e}")
            return
    else:
        print(f"Reading EPUB...")
        chapters = extract_chapters(epub_path)
        
    if not chapters:
        print("No content found.")
        return
        
    print(f"Found {len(chapters)} chapters/blocks.")
    
    # 3. Ask for Range
    print("\nEnter chapter range (e.g., 1-10, 1,3,5 or 'all')")
    range_str = input(f"Select chapters [Default: 1]: ").strip()
    if not range_str:
        range_str = "1"
        
    indices = parse_range(range_str, len(chapters))
    print(f"Will process {len(indices)} chapters: {[i+1 for i in indices]}")
    
    # 4. Ask for Background Image
    print("\nEnter background image path (optional)")
    bg_path = input("Press Enter for black background: ").strip()
    if bg_path and not os.path.exists(bg_path):
        print("Background image not found. Falling back to black background.")
        bg_path = None
        
    # 5. Load state
    import json
    status_path = os.path.join(paths["root"], "status.json")
    if os.path.exists(status_path):
        try:
            with open(status_path, 'r') as f:
                state = json.load(f)
        except:
            state = {"chapters": {}}
    else:
        state = {"chapters": {}}
        
    # 6. Process Chapters
    for i in indices:
        ch_num = str(i + 1)
        if state["chapters"].get(ch_num, {}).get("status") == "done":
            print(f"\n>>> Chapter {ch_num} is already done. Skipping. <<<")
            continue
            
        text = chapters[i]
        print(f"\n>>> Processing Chapter {ch_num} <<<")
        
        # Split text if it's too long
        chunks = split_text(text, max_words=5000)
        print(f"Chapter divided into {len(chunks)} chunk(s).")
        chapter_success = True
        for j, chunk in enumerate(chunks):
            print(f"  Chunk {j+1}/{len(chunks)}:")
            
            base_name = f"ch{i+1}_chunk_{j}"
            audio_path = os.path.join(paths["audio"], f"{base_name}.mp3")
            image_path = os.path.join(paths["images"], f"{base_name}.jpg")
            video_path = os.path.join(paths["videos"], f"{base_name}.mp4")
            
            # Generate Audio
            print("    Generating audio...")
            success = generate_audio_sync(chunk, audio_path)
            if not success:
                print(f"    Failed to generate audio for Chapter {i+1} Chunk {j+1}")
                chapter_success = False
                continue
                
            # Generate Image (Media Player Style)
            print("    Generating UI image...")
            title = epub_name
            subtitle = f"Chapter {i+1} (Part {j+1})"
            create_player_image(image_path, title, subtitle, bg_path)
            
            # Create Video
            print("    Muxing into video...")
            success = create_video(image_path, audio_path, video_path)
            
            # Cleanup intermediate files to save space
            if success:
                print(f"    Cleanup: Removing temporary audio and image files.")
                if os.path.exists(audio_path):
                    os.remove(audio_path)
                if os.path.exists(image_path):
                    os.remove(image_path)
                print(f"    Success! Video saved: {video_path}")
            else:
                print(f"    Failed to create video for Chapter {i+1} Chunk {j+1}")
                chapter_success = False
                
        # Update state if chapter was fully successful
        if chapter_success:
            state["chapters"][ch_num] = {"status": "done"}
            with open(status_path, 'w') as f:
                json.dump(state, f, indent=4)
                
    print("\n=========================================")
    print("         All Processing Complete!        ")
    print("=========================================")

if __name__ == "__main__":
    main()
