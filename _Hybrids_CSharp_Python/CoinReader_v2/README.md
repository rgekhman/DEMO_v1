# CoinReader_v2

A coin-recognition prototype that pairs a C# WinForms webcam client with a Python computer-vision backend. The client captures video frames of coins, and a SIFT (Scale-Invariant Feature Transform) feature-matching pipeline in Python identifies a coin's denomination by comparing it against a library of previously captured "model" images.

### Architecture

The two halves communicate by shelling out: the C# app launches Python scripts as external processes and reads their stdout, rather than through any RPC/API layer.

```
Client/ (C#, WinForms)          main/ (Python, SIFT / OpenCV pipeline)
─────────────────────           ──────────────────────────────────────
main.cs (Form)                  sift.py                (SIFT wrapper via vlfeat)
  - webcam capture (AForge)     sift_build_descriptors.py    (batch: build .sift/.png for a folder)
  - save "model" frames         sift_build_single_descriptor.py (single-file variant)
  - save "scene" frames         perform_sift_matching.py     (match one scene vs. all models)
  - Process.Start(python.exe)   build_all_descriptors_main.py (rebuilds all denominations)
    → captures stdout           _lib/imtools.py, _lib/pca.py (image utility helpers)
```

- **Client** (`Client/`) — a .NET Framework 4.6.1 WinForms app (`ComputerVision.sln`, project `csharp_client.csproj`). Uses `AForge.Video`/`AForge.Video.DirectShow` to enumerate webcams and stream frames. A tree-menu (`tvMenu`) drives all actions: start/stop capture, save the current frame as a **model** (a reference/training image) or a **scene** (an image to identify), browse saved models/scenes, add a model or scene to the descriptor database, run SIFT detection against the database, and rebuild all descriptors.
- **main** (`main/`) — Python scripts built around `sift.py`, which wraps the external **VLFeat** `sift.exe` binary (expected at `_vlfeat\bin\0.9.4.1\sift.exe`) to extract SIFT keypoints/descriptors from an image and match descriptor sets between two images (`match`, two-sided `match_twosided`).

### Data layout (`main/_img`)

Images are organized by coin denomination in cents (`_01`, `_05`, `_10`, `_25`) under two categories:

- `_models\_<denom>\` — reference photos of a known coin.
- `_scenes\_<denom>\` — captured photos to be identified.

Each of those folders gets two generated subfolders once descriptors are built:
- `_sift\` — raw SIFT descriptor files (`.sift`, produced by `vlfeat`).
- `_features\` — a rendered PNG visualizing detected keypoints as circles, for visual inspection.

### Workflow

1. **Capture** — in the client, start the webcam, and use "Save Model"/"Save Scene" to snapshot frames to `main\_img\_models` / `main\_img\_scenes` (timestamped filenames).
2. **Build descriptors** — "Add Model to DB" / "Add Scene to DB" run `sift_build_single_descriptor.py` for one image; "Rebuild Descriptors" runs `build_all_descriptors_main.py`, which batch-runs `sift_build_descriptors.py` across all four denominations for both models and scenes.
3. **Match** — "Detect" runs `perform_sift_matching.py --filename <scene>.jpg`, which two-sided-matches the scene's SIFT descriptors against every model descriptor file for the inferred (or given) denomination and reports which model(s) scored matches, along with the denomination/year parsed from the matching filename.

### Running it

- **Client**: open `ComputerVision.sln` in Visual Studio, build/run `Client` (targets .NET Framework 4.6.1).
- **Python**: run scripts from the `main\` directory (they use relative `_img\...` paths and `os.getcwd()`), e.g.:
  ```
  python sift_build_descriptors.py --denomination 25 --imagetype model
  python perform_sift_matching.py --filename 25_1956_2.jpg
  ```
  Requires `Pillow`, `numpy`/`pylab`, `matplotlib`, and the VLFeat `sift.exe` binary present at `_vlfeat\bin\0.9.4.1\sift.exe` relative to the working directory (not included in this repo).

### Notes / known limitations

- **Hardcoded machine names**: `run_python_cmd` in [main.cs](Client/main.cs) only knows how to locate the Python interpreter on two specific hostnames (`RGEK-LAPTOP-01`/`02`) — on any other machine it silently returns without running anything. `RGEK-LAPTOP-01` reads `python.exe` from `App.config`'s `PythonExe` key; `RGEK-LAPTOP-02` has a hardcoded path.
- **VLFeat dependency**: `sift.py` shells out to a specific VLFeat binary version (`0.9.4.1`) that isn't checked into the repo — the SIFT pipeline won't run without it.
- **`.gitignore`-worthy generated data**: the `_sift`/`_features` subfolders and their contents are pipeline output, not source, and could be regenerated from the `_models`/`_scenes` source images.
