# EPUB to Video Pipeline - V4 Plan

## Goal
Optimize FFmpeg video generation speed using presets and add UI customization options (card size, colors) to the configuration file.

## Tasks
- [ ] Task 1: Update `config.ini` with FFmpeg preset option and UI customization variables (card size, colors). → Verify: File contains new options.
- [ ] Task 2: Update `core/config_manager.py` to parse the new UI settings (integers and strings). → Verify: Settings are loaded correctly.
- [ ] Task 3: Update `media_generator/video.py` to accept and use the FFmpeg preset (e.g., `ultrafast`) from config. → Verify: FFmpeg command includes the preset.
- [ ] Task 4: Update `core/image_gen.py` to use custom card dimensions and colors from the config. → Verify: Image is generated with custom sizes/colors if provided.
- [ ] Task 5: Update `main.py` to pass the new UI and FFmpeg settings from config to the respective modules. → Verify: Full run respects the new settings.

## Done When
- [ ] FFmpeg uses the `ultrafast` preset by default (or user-defined).
- [ ] Video generation takes significantly less time.
- [ ] UI elements (card size, colors) can be customized via `config.ini`.

## Notes
- FFmpeg presets: `ultrafast`, `superfast`, `veryfast`, `faster`, `fast`, `medium`, `slow`, `slower`, `veryslow`.
- UI settings will simulate CSS by allowing pixel sizes and hex colors in the INI file.
