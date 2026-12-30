# Gesture Mouse

![Python](https://img.shields.io/badge/Python-3.11-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)
![Version](https://img.shields.io/badge/Version-0.0.0-blue)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

Gesture Mouse is an experimental human-computer interaction system that enables users to control their computers through hand gestures without physically touching a mouse.

The project explores computer vision, real-time hand tracking, gesture recognition and touchless interaction.

The long-term objective is to develop a wireless wearable gesture glove capable of providing intuitive computer interaction.

## Current Version — V0

The initial prototype uses a standard webcam to detect and interpret hand gestures in real time. No additional hardware is required.

## Features

- Real-time hand landmark detection
- Gesture-based cursor movement
- Left-click and right-click
- Drag and drop
- Vertical scrolling
- Swipe-based browser tab switching
- Swipe-based application switching
- Cursor smoothing
- Preview mode
- Manual activation and pause controls
- Emergency mouse fail-safe

## Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- PyAutoGUI
- Computer Vision
- Geometric gesture classification

## System Architecture

Webcam → Frame Processing → Hand Landmark Detection → Gesture Classification → Action Mapping → Operating System

MediaPipe detects hand landmarks from webcam frames. A geometric classification algorithm interprets finger positions and distances. Recognized gestures are translated into mouse and keyboard actions through PyAutoGUI.

## Installation

Clone the repository:

```bash
git clone https://github.com/hemanthreddyv-ai/gesture-mouse.git
cd gesture-mouse
```

Create a virtual environment on Windows:

```powershell
py -3.11 -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Usage

Run the application:

```powershell
.\.venv\Scripts\python.exe main.py
```

Select the webcam window and press **M** to activate gesture control.

Press **Q** to exit while the webcam window is focused.

### Preview Mode

```powershell
.\.venv\Scripts\python.exe main.py --preview
```

Preview mode allows gesture recognition without executing mouse or keyboard actions.

## Gesture Controls

| Gesture | Action |
|---|---|
| Index finger extended | Cursor movement |
| Thumb and index finger touching | Left-click / drag |
| Thumb and middle finger touching | Right-click |
| Index and middle fingers extended apart | Scroll |
| Two fingers together, swipe right | Next browser tab |
| Two fingers together, swipe left | Previous browser tab |
| Two fingers together, swipe up | Switch application |
| Two fingers together, swipe down | Reverse application switching |
| M | Activate / pause |
| Q | Quit |

## Project Structure

```text
gesture-mouse/
├── main.py
├── gestures.py
├── test_gestures.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Testing

Run the automated tests:

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

## Known Limitations

- Noticeable cursor movement latency.
- Occasional gesture misclassification.
- Recognition performance depends on lighting and camera quality.
- Fixed gesture classification thresholds.
- Limited adaptability to different hand orientations.
- Performance benchmarks have not yet been established.

## Development Roadmap

- [x] V0 — Functional webcam-based prototype
- [ ] V0.1 — Latency reduction and gesture recognition improvements
- [ ] V0.2 — Gesture calibration and customization
- [ ] V0.3 — Reliability testing and performance benchmarking
- [ ] V1 — Wireless wearable gesture glove prototype

## Privacy

The current prototype processes webcam frames locally. It does not intentionally record or transmit webcam footage.

## Development Approach

This is an independent educational engineering project developed with AI-assisted programming, manual testing and iterative refinement.

## Author

**Vakamalla Hemanth Reddy**

Bachelor's Student in Artificial Intelligence  
ECE Paris, France

[LinkedIn](https://www.linkedin.com/in/hemanth-reddy-vakamalla-aa72a744a)

## License

This project is distributed under the MIT License.
