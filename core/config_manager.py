import configparser
import os

def load_config(novel_name=None, config_path="config.ini"):
    """
    Loads configuration from an INI file.
    Merges GLOBAL settings with novel-specific overrides if provided.
    
    Args:
        novel_name (str): The name of the novel (matches section name).
        config_path (str): Path to the config file.
        
    Returns:
        dict: Merged settings.
    """
    config = configparser.ConfigParser(interpolation=None)
    
    if not os.path.exists(config_path):
        print(f"Config file not found at {config_path}. Using hardcoded defaults.")
        # Return defaults if file missing
        return {
            "voice": "en-US-AriaNeural",
            "speed": "+0%",
            "pitch": "+0Hz",
            "remove_urls": True,
            "remove_patterns": [],
            "custom_title": None,
            "image_path": None
        }
        
    config.read(config_path)
    
    settings = {}
    
    # 1. Load Globals
    if 'GLOBAL' in config:
        for key, value in config['GLOBAL'].items():
            settings[key] = value
            
    # 2. Load Novel Specific Overrides
    if novel_name and novel_name in config:
        print(f"Found custom settings for novel: {novel_name}")
        for key, value in config[novel_name].items():
            settings[key] = value
            
    # 3. Post-process types
    # Boolean
    if 'remove_urls' in settings:
        settings['remove_urls'] = str(settings['remove_urls']).lower() == 'true'
        
    # List
    if 'remove_patterns' in settings and settings['remove_patterns']:
        settings['remove_patterns'] = [p.strip() for p in settings['remove_patterns'].split(',') if p.strip()]
    else:
        settings['remove_patterns'] = []
        
    # Integers
    for key in ['card_width', 'card_height']:
        if key in settings:
            try:
                settings[key] = int(settings[key])
            except ValueError:
                print(f"Warning: Invalid integer for {key} in config. Using string value.")
        
    return settings

if __name__ == "__main__":
    # Test loading
    print("Testing config manager...")
    cfg = load_config("returnofcultivation")
    print(f"Loaded config: {cfg}")
