# EPUB to Video Pipeline

## Goal
Create a Python CLI app to convert EPUB chapters to 1 FPS videos with audio generated via edge-tts, handling low-spec hardware (8GB RAM).

## Tasks
- [ ] Task 1: Set up project folders (`epub_parser`, `media_generator`, `core`) and install `edge-tts`. → Verify: Folders exist and `edge-tts` is importable.
- [ ] Task 2: Implement EPUB text extraction and intelligent paragraph-aware splitter in `epub_parser`. → Verify: Long texts are split before limit at paragraph boundaries.
- [ ] Task 3: Implement TTS generation using `edge-tts` in `media_generator`. → Verify: Audio file generated correctly.
- [ ] Task 4: Implement FFmpeg 1 FPS video muxing in `media_generator`. → Verify: Video plays with audio and static image.
- [ ] Task 5: Implement fallback image generation (black screen or text) in `core`. → Verify: Image created when missing.
- [ ] Task 6: Create main CLI script to orchestrate the pipeline. → Verify: Run script with EPUB file produces video.

## Done When
- [ ] Can convert an EPUB file to a video with audio and a static image.
- [ ] Handles long chapters by splitting at paragraph boundaries.
- [ ] Works on 8GB RAM without crashing.

## Notes
- Created in project root as per `plan-writing` skill instructions (avoiding `docs/` as per skill "NEVER" rule).
