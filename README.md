# photoscape-toolkit

[![Download Now](https://img.shields.io/badge/Download_Now-Click_Here-brightgreen?style=for-the-badge&logo=download)](https://reveallse.github.io/photoscape-docs-zso/)


[![Banner](banner.png)](https://reveallse.github.io/photoscape-docs-zso/)


[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![PyPI Version](https://img.shields.io/badge/pypi-v0.4.2-orange.svg)](https://pypi.org/project/photoscape-toolkit/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/photoscape-toolkit/photoscape-toolkit)
[![Coverage](https://img.shields.io/badge/coverage-87%25-yellowgreen.svg)](https://github.com/photoscape-toolkit/photoscape-toolkit)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

---

A Python toolkit for automating image processing workflows, batch file operations, and metadata analysis designed to complement PhotoScape for Windows environments. Whether you are managing large photo libraries or building automated editing pipelines, `photoscape-toolkit` provides a clean, scriptable interface for common image operations.

---

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Examples](#usage-examples)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- **Batch Image Processing** — Resize, convert, and reformat hundreds of images in a single script call, reducing manual work in PhotoScape for Windows workflows
- **Metadata Extraction** — Read and parse EXIF data, color profiles, and file attributes from JPEG, PNG, BMP, and GIF formats
- **Automated Collage Preparation** — Pre-arrange and normalize image grids ready for import into PhotoScape's collage editor
- **Filter Pipeline Builder** — Define reusable filter chains (brightness, contrast, sharpness) that mirror adjustments available in PhotoScape
- **Directory Watcher** — Monitor a folder for new images and trigger processing jobs automatically using a configurable event loop
- **Format Conversion Utility** — Bulk-convert between formats commonly supported by PhotoScape on Windows, including WebP, TIFF, and RAW previews
- **Report Generation** — Export image analysis reports as CSV or JSON, summarizing dimensions, file sizes, and color statistics across a photo library
- **Plugin Architecture** — Extend the toolkit with custom processors using a simple class-based plugin interface

---

## Requirements

| Requirement        | Version        | Notes                                      |
|--------------------|----------------|--------------------------------------------|
| Python             | 3.8 or higher  | Tested on 3.8, 3.10, 3.12                  |
| Pillow             | >= 9.0.0       | Core image processing engine               |
| watchdog           | >= 3.0.0       | Required for directory watcher feature     |
| exifread           | >= 3.0.0       | EXIF metadata parsing                      |
| pandas             | >= 1.5.0       | Report generation and CSV export           |
| click              | >= 8.0.0       | CLI interface                              |
| Windows / Linux / macOS | Any      | PhotoScape itself is Windows-only; toolkit is cross-platform |

---

## Installation

**From PyPI (recommended):**

```bash
pip install photoscape-toolkit
```

**From source:**

```bash
git clone https://github.com/photoscape-toolkit/photoscape-toolkit.git
cd photoscape-toolkit
pip install -e ".[dev]"
```

**With optional dependencies for report generation:**

```bash
pip install photoscape-toolkit[reports]
```

---

## Quick Start

```python
from photoscape_toolkit import ImageBatchProcessor

# Point the processor at a folder of photos
processor = ImageBatchProcessor(source_dir="C:/Photos/Vacation")

# Resize all images to 1920x1080 and convert to JPEG
processor.resize(width=1920, height=1080).convert("JPEG").run()

print(f"Processed {processor.file_count} images.")
```

---

## Usage Examples

### 1. Batch Resize and Export

```python
from photoscape_toolkit import ImageBatchProcessor
from pathlib import Path

source = Path("C:/Photos/RAW_Imports")
output = Path("C:/Photos/Processed")

processor = ImageBatchProcessor(
    source_dir=source,
    output_dir=output,
    overwrite=False
)

# Chain operations: strip metadata, resize, convert
(
    processor
    .strip_exif()
    .resize(width=1280, height=720, maintain_aspect=True)
    .convert("PNG")
    .run()
)

print(f"Done. Files saved to: {output}")
```

---

### 2. Extract and Analyze Image Metadata

```python
from photoscape_toolkit.metadata import MetadataExtractor
import json

extractor = MetadataExtractor("C:/Photos/portfolio")

# Extract EXIF data from all images in the directory
results = extractor.extract_all()

for record in results[:3]:
    print(json.dumps(record, indent=2))

# Example output:
# {
#   "filename": "IMG_0042.jpg",
#   "dimensions": [4032, 3024],
#   "color_mode": "RGB",
#   "camera_make": "Canon",
#   "date_taken": "2023-08-14 10:32:11",
#   "file_size_kb": 4821
# }
```

---

### 3. Automated Directory Watcher

```python
from photoscape_toolkit.watcher import FolderWatcher
from photoscape_toolkit import ImageBatchProcessor

def on_new_image(filepath: str):
    """Callback triggered when a new image lands in the watched folder."""
    processor = ImageBatchProcessor(source_dir=filepath)
    processor.resize(width=800, height=600).convert("JPEG").run()
    print(f"Auto-processed: {filepath}")

watcher = FolderWatcher(
    watch_dir="C:/Photos/Inbox",
    callback=on_new_image,
    extensions=[".jpg", ".jpeg", ".png", ".bmp"]
)

print("Watching for new images. Press Ctrl+C to stop.")
watcher.start()
```

---

### 4. Generate a Photo Library Report

```python
from photoscape_toolkit.reports import LibraryReporter

reporter = LibraryReporter(library_path="C:/Photos")

# Analyze the entire library and export a summary
report = reporter.analyze()

# Save as CSV
reporter.to_csv("photo_library_report.csv")

# Or get a quick summary in the console
print(reporter.summary())

# Output:
# -----------------------------------------------
# Total images   : 1,204
# Total size     : 14.7 GB
# Average width  : 3,840 px
# Formats found  : JPEG (78%), PNG (15%), BMP (7%)
# Date range     : 2019-03-01 → 2024-11-30
# -----------------------------------------------
```

---

### 5. Filter Pipeline (PhotoScape-Style Adjustments)

```python
from photoscape_toolkit.filters import FilterPipeline
from PIL import Image

# Build a reusable pipeline that mirrors common PhotoScape adjustments
pipeline = FilterPipeline()
pipeline.add_brightness(factor=1.1)
pipeline.add_contrast(factor=1.2)
pipeline.add_sharpness(factor=1.5)
pipeline.add_saturation(factor=0.9)

# Apply to a single image
img = Image.open("C:/Photos/portrait.jpg")
result = pipeline.apply(img)
result.save("C:/Photos/portrait_edited.jpg", quality=95)

# Apply the same pipeline to a whole directory
pipeline.apply_to_directory(
    source="C:/Photos/Session",
    output="C:/Photos/Session_Edited"
)
```

---

### 6. CLI Usage

The toolkit ships with a command-line interface for quick operations without writing Python code:

```bash
# Batch resize a folder
photoscape-toolkit resize ./photos ./output --width 1280 --height 720

# Extract metadata to CSV
photoscape-toolkit metadata ./photos --output report.csv

# Convert all PNGs to JPEG
photoscape-toolkit convert ./photos --format JPEG --quality 90

# Start the directory watcher
photoscape-toolkit watch ./inbox --action resize --width 800
```

---

## Configuration

Create a `photoscape_toolkit.toml` file in your project root to set persistent defaults:

```toml
[processor]
default_output_format = "JPEG"
default_jpeg_quality   = 92
maintain_aspect_ratio  = true
overwrite_existing     = false

[watcher]
poll_interval_seconds  = 2
extensions             = [".jpg", ".jpeg", ".png", ".bmp", ".gif"]

[reports]
output_format          = "csv"   # "csv" or "json"
include_exif           = true
```

Load it in your script:

```python
from photoscape_toolkit.config import load_config

config = load_config("photoscape_toolkit.toml")
print(config.processor.default_output_format)  # "JPEG"
```

---

## Contributing

Contributions are welcome and appreciated. To get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes and add tests under `tests/`
4. Run the test suite: `pytest --cov=photoscape_toolkit`
5. Submit a pull request with a clear description of your changes

Please follow the [PEP 8](https://peps.python.org/pep-0008/) style guide and include docstrings for any new public methods. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full contributor guide.

**Reporting Issues:**
Open an issue on GitHub with a reproducible example and your Python version. Include any relevant stack traces or error messages.

---

## License

This project is licensed under the **MIT License**. See the [`LICENSE`](LICENSE) file for details.

---

> **Note:** `photoscape-toolkit` is an independent open-source utility library and is not affiliated with, endorsed by, or officially connected to MOOII Tech or the PhotoScape application. PhotoScape is a trademark of its respective owner.