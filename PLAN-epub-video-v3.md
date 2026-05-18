# EPUB to Video Pipeline - V3 Plan

## Goal
Upgrade the app to support a configuration file (`config.ini`), smart text removal (URLs, profanity), per-novel custom rules, and improved chapter title extraction from EPUB filenames/content.

## Tasks
- [ ] Task 1: Create a default `config.ini` file with global settings and an example novel section. → Verify: File exists with correct structure.
- [ ] Task 2: Implement `core/config_manager.py` to load settings and merge global/novel-specific rules. → Verify: Can read settings correctly in Python.
- [ ] Task 3: Update `epub_parser/parser.py` to extract clean chapter titles from EPUB item names (e.g., `1_Chapter-253-Group-Travel.xhtml` → `Chapter 253: Group Travel`). → Verify: Extracted titles match expected format.
- [ ] Task 4: Implement text cleanup (Smart Removal) for URLs and custom patterns in `epub_parser/parser.py` or a helper. → Verify: URLs are removed from sample text.
- [ ] Task 5: Update `media_generator/tts.py` to support custom voice, speed, and pitch parameters from the config. → Verify: TTS respects speed/pitch settings.
- [ ] Task 6: Update `core/image_gen.py` to drop "(Part X)" from the title as requested by the user. → Verify: Image title shows only the clean chapter name.
- [ ] Task 7: Update `main.py` to integrate the config system and the new title extraction. → Verify: Full run uses config values.

## Done When
- [ ] App reads from `config.ini`.
- [ ] URLs are automatically removed.
- [ ] Chapter titles are extracted accurately from file names or content.
- [ ] Image titles are clean without part numbers.
- [ ] TTS respects speed and pitch settings.

## Notes
- We will use Python's built-in `configparser`.
- Regex will be used for URL removal.
