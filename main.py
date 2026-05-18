import os
from epub_parser.parser import extract_chapters, split_text, parse_range
from media_generator.tts import generate_audio_sync
from media_generator.video import create_video
from core.image_gen import create_player_image
from core.file_manager import setup_process_dirs
from core.config_manager import load_config

def main():
    print("=========================================")
    print("       EPUB to Video Converter V3        ")
    print("=========================================")
    
    # 1. Ask for EPUB path
    epub_path = input("Enter EPUB or TXT file path: ").strip()
    if not os.path.exists(epub_path):
        print(f"File not found: {epub_path}")
        return
        
    # Setup directories based on file name
    paths = setup_process_dirs(epub_path)
    epub_name = os.path.splitext(os.path.basename(epub_path))[0]
    
    # Load configuration
    print("Loading configuration...")
    settings = load_config(epub_name)
    print(f"Active Settings: Voice={settings.get('voice')}, Speed={settings.get('speed')}, Pitch={settings.get('pitch')}")
    
    # 2. Read content
    if epub_path.endswith('.txt'):
        print(f"Reading Text file...")
        try:
            with open(epub_path, 'r', encoding='utf-8') as f:
                # For text files, create a single chapter with the filename as title
                chapters = [{"title": epub_name, "text": f.read()}]
        except Exception as e:
            print(f"Error reading text file: {e}")
            return
    else:
        print(f"Reading EPUB...")
        chapters = extract_chapters(epub_path, settings)
        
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
    
    # 4. Ask for Background Image (Override config if provided)
    print("\nEnter background image path (optional)")
    bg_path = input("Press Enter to use default/config background: ").strip()
    
    # Determine final background image
    final_bg_path = None
    if bg_path and os.path.exists(bg_path):
        final_bg_path = bg_path
    elif settings.get('image_path') and os.path.exists(settings.get('image_path')):
        final_bg_path = settings.get('image_path')
        print(f"Using background from config: {final_bg_path}")
        
    # Determine final novel title for display
    final_title = settings.get('custom_title') if settings.get('custom_title') else epub_name
    
    # Load state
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
        
    # 5. Process Chapters
    for i in indices:
        ch_num = str(i + 1)
        if state["chapters"].get(ch_num, {}).get("status") == "done":
            print(f"\n>>> Chapter {ch_num} is already done. Skipping. <<<")
            continue
            
        ch_data = chapters[i]
        text = ch_data['text']
        # Use extracted title, or fallback to Chapter X
        ch_title = ch_data['title'] if ch_data['title'] else f"Chapter {ch_num}"
        
        print(f"\n>>> Processing: {ch_title} <<<")
        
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
            success = generate_audio_sync(
                chunk, 
                audio_path, 
                voice=settings.get('voice'),
                rate=settings.get('speed'),
                pitch=settings.get('pitch')
            )
            if not success:
                print(f"    Failed to generate audio for {ch_title} Chunk {j+1}")
                chapter_success = False
                continue
                
            # Generate Image (Media Player Style)
            print("    Generating UI image...")
            # We pass the clean title. image_gen.py will remove (Part X) if we accidentally passed it,
            # but here we pass the clean ch_title directly.
            create_player_image(image_path, final_title, ch_title, final_bg_path, settings=settings)
            
            # Create Video
            print("    Muxing into video...")
            success = create_video(image_path, audio_path, video_path, preset=settings.get('ffmpeg_preset', 'ultrafast'))
            
            # Cleanup intermediate files to save space
            if success:
                print(f"    Cleanup: Removing temporary audio and image files.")
                if os.path.exists(audio_path):
                    os.remove(audio_path)
                if os.path.exists(image_path):
                    os.remove(image_path)
                print(f"    Success! Video saved: {video_path}")
            else:
                print(f"    Failed to create video for {ch_title} Chunk {j+1}")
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
