import asyncio
import edge_tts

async def generate_audio(text, output_path, voice="en-US-AvaNeural", rate="+0%", pitch="+0Hz"):
    """
    Generates audio from text using edge-tts and saves it as an MP3.
    
    Args:
        text (str): The text to speak.
        output_path (str): Path to save the output MP3 file.
        voice (str): The voice to use.
        rate (str): Speed adjustment (e.g., "+10%", "-10%").
        pitch (str): Pitch adjustment (e.g., "+10Hz", "-10Hz").
    """
    try:
        communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        await communicate.save(output_path)
        print(f"Audio saved successfully to {output_path}")
        return True
    except Exception as e:
        print(f"Error generating audio: {e}")
        return False

def generate_audio_sync(text, output_path, voice="en-US-AvaNeural", rate="+0%", pitch="+0Hz"):
    """
    Synchronous wrapper for generate_audio.
    """
    return asyncio.run(generate_audio(text, output_path, voice, rate, pitch))

if __name__ == "__main__":
    # Quick test
    print("TTS module loaded.")
    # Example usage:
    # generate_audio_sync("Hello world", "test.mp3")
