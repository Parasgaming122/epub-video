# EPUB to Video Pipeline - V2 Plan

## Goal
Upgrade the app to support asset-centric file management under a `process/` folder, an interactive CLI, processing ranges of chapters, and generating a premium "media player" style background image for the video.

## Tasks
- [ ] Task 1: Create `process/` folder structure management in `core` or a new module. → Verify: Folders like `process/{epub_name}/[audio, images, videos]` are created.
- [ ] Task 2: Implement advanced "media player" style image generation in `core/image_gen.py` (rounded card, progress bar, text overlay, and simple shapes for icons). → Verify: Generated image matches the user's reference style.
- [ ] Task 3: Update `epub_parser/parser.py` or create a wrapper to handle selecting ranges of chapters (e.g., 1-10). → Verify: Can extract a subset of chapters.
- [ ] Task 4: Rewrite `main.py` to be interactive (ask for EPUB path, chapter range, background image path) and orchestrate the V2 pipeline. → Verify: Run `main.py` interactively and produce the structured output.
- [ ] Task 5: Implement simple state tracking (e.g., `status.json`) to allow resuming interrupted jobs. → Verify: Interrupted job picks up where it left off.

## Done When
- [ ] CLI is fully interactive.
- [ ] Videos are generated with the new premium UI style.
- [ ] Files are organized by asset type under `process/{epub_name}/`.
- [ ] Supports processing ranges of chapters.

## Notes
- The image generation will use Pillow to simulate a UI card with text and controls.
- We will assume standard fonts are available or fall back gracefully.
