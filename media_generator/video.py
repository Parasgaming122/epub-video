import subprocess
import os

def create_video(image_path, audio_path, output_path, preset="ultrafast"):
    """
    Creates a 1 FPS video from a static image and audio file using FFmpeg.
    
    Args:
        image_path (str): Path to the static image.
        audio_path (str): Path to the audio file (MP3).
        output_path (str): Path to save the output video (MP4).
        preset (str): FFmpeg speed preset (e.g., 'ultrafast').
    """
    # FFmpeg command for 1 FPS video with static image
    command = [
        'ffmpeg',
        '-y', # Overwrite output file if it exists
        '-loop', '1',
        '-r', '1',
        '-i', image_path,
        '-i', audio_path,
        '-c:v', 'libx264',
        '-preset', preset,
        '-tune', 'stillimage',
        '-c:a', 'aac',
        '-b:a', '192k',
        '-pix_fmt', 'yuv420p',
        '-shortest',
        output_path
    ]
    
    try:
        # Run FFmpeg command
        # We don't use capture_output=True for large outputs, but for 1 FPS it should be small.
        # However, to avoid blocking or memory issues on low-spec hardware, we let it print to stdout/stderr.
        print(f"Running FFmpeg to create video: {output_path}")
        result = subprocess.run(command, check=True)
        print(f"Video created successfully: {output_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg failed with exit code {e.returncode}")
        return False
    except FileNotFoundError:
        print("FFmpeg not found. Please ensure FFmpeg is installed and added to your system PATH.")
        return False

if __name__ == "__main__":
    print("Video module loaded.")
