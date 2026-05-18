import argparse
import os
from epub_parser.parser import extract_chapters, split_text
from media_generator.tts import generate_audio_sync
from media_generator.video import create_video
from core.image_gen import create_fallback_image

def main():
    parser = argparse.ArgumentParser(description="Convert EPUB to Video")
    parser.add_argument("epub_path", help="Path to the EPUB file")
    parser.add_argument("--chapter", type=int, default=0, help="Chapter index to process (default: 0)")
    parser.add_argument("--output_dir", default="output", help="Output directory (default: output)")
    args = parser.parse_args()
    
    # Verify EPUB exists
    if not os.path.exists(args.epub_path):
        print(f"File not found: {args.epub_path}")
        return
        
    # Create output directory
    os.makedirs(args.output_dir, exist_ok=True)
    
    if args.epub_path.endswith('.txt'):
        print(f"Reading Text file: {args.epub_path}")
        try:
            with open(args.epub_path, 'r', encoding='utf-8') as f:
                chapters = [f.read()]
        except Exception as e:
            print(f"Error reading text file: {e}")
            return
    else:
        print(f"Reading EPUB: {args.epub_path}")
        chapters = extract_chapters(args.epub_path)
        
    if not chapters:
        print("No chapters found or error processing file.")
        return
        
    print(f"Found {len(chapters)} chapter(s)/text block(s).")
    
    if args.chapter >= len(chapters) or args.chapter < 0:
        print(f"Invalid chapter index {args.chapter}. Available indices: 0 to {len(chapters)-1}")
        return
        
    text = chapters[args.chapter]
    print(f"Processing chapter {args.chapter}...")
    
    # Split text if it's too long
    print("Checking text length and splitting if necessary...")
    chunks = split_text(text, max_words=5000)
    print(f"Text divided into {len(chunks)} chunk(s).")
    
    for i, chunk in enumerate(chunks):
        print(f"\n--- Processing Chunk {i+1}/{len(chunks)} ---")
        
        # Define paths
        base_name = f"ch{args.chapter}_chunk_{i}"
        audio_path = os.path.join(args.output_dir, f"{base_name}.mp3")
        image_path = os.path.join(args.output_dir, f"{base_name}.jpg")
        video_path = os.path.join(args.output_dir, f"{base_name}.mp4")
        
        # 1. Generate Audio (TTS)
        print("Generating audio...")
        success = generate_audio_sync(chunk, audio_path)
        if not success:
            print(f"Failed to generate audio for chunk {i}")
            continue
            
        # 2. Generate Fallback Image
        # Using filename as novel name and chapter index as title
        novel_name = os.path.basename(args.epub_path)
        title = f"Chapter {args.chapter} (Part {i+1})"
        print("Generating fallback image...")
        create_fallback_image(image_path, title, novel_name)
        
        # 3. Mux Audio and Image into Video
        print("Muxing audio and video...")
        success = create_video(image_path, audio_path, video_path)
        
        # 4. Cleanup temporary files
        if success:
            print(f"Cleanup: Removing temporary audio and image files.")
            if os.path.exists(audio_path):
                os.remove(audio_path)
            if os.path.exists(image_path):
                os.remove(image_path)
            print(f"Success! Video saved to: {video_path}")
        else:
            print(f"Failed to create video for chunk {i}")

if __name__ == "__main__":
    main()
