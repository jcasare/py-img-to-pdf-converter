# Image to PDF Converter

A lightweight desktop application that converts multiple images into a single PDF document. Built with Python and Tkinter for a simple, user-friendly GUI experience.

---

## Features

- Select multiple images at once (JPG, JPEG, PNG)
- Preview selected files in a listbox before converting
- Custom PDF filename support
- Choose where to save the output PDF
- Automatic image scaling to fit standard letter-size pages
- Images centered on each page with white backgrounds
- One image per page

---

## Demo

1. Launch the app — a centered window appears
2. Click **Select Image(s)** to browse and select your images
3. Selected filenames appear in the list
4. Optionally enter a custom PDF name
5. Click **Convert to PDF** and choose where to save
6. Done — your PDF is ready

---

## Installation

### Prerequisites

- Python 3.x
- tkinter (usually comes with Python; on some Linux distros you may need `sudo apt install python3-tk`)

### Install Dependencies

```bash
pip install pillow reportlab
```

---

## Usage

```bash
python main.py
```

The GUI window will open. From there:

1. Click **Select Image(s)** to open the file browser
2. Select one or more images (hold `Ctrl`/`Cmd` to select multiple)
3. Enter a name in the **PDF Name** field (optional — defaults to "output")
4. Click **Convert to PDF**
5. Choose the save location in the dialog
6. Your PDF will be created with one image per page

---

## Project Structure

```
img-to-pdf/
├── main.py        # Application source code
└── README.md      # This file
```

---

## How It Works

The app uses three main libraries:

| Library | Purpose |
|---------|---------|
| `tkinter` | GUI framework — buttons, file dialogs, listbox |
| `Pillow` | Opens images and reads their dimensions |
| `ReportLab` | Generates the PDF and draws images onto pages |

**Conversion process:**

1. User selects images via file dialog
2. For each image:
   - Calculate scale factor to fit within 540×720 points (with margins)
   - Center the scaled image on a 612×792 point page (US Letter)
   - Draw white background, then the image
   - Add a new page
3. Save the final PDF to user-specified location

---

## Technologies

- **Python 3**
- **Tkinter** — Standard library GUI toolkit
- **Pillow** — Image processing
- **ReportLab** — PDF generation

---

## What I Learned

Building this project helped me practice:

- **Tkinter GUI development** — Creating windows, buttons, entry fields, listboxes, and file dialogs
- **Event-driven programming** — Binding button clicks to functions
- **Working with external libraries** — Using Pillow for image handling and ReportLab for PDF generation
- **Coordinate math** — Calculating scale factors and centering positions for proper image placement
- **File dialogs** — Both `askopenfilenames` (multi-select) and `asksaveasfilename` for user-friendly file handling

---

## License

MIT
