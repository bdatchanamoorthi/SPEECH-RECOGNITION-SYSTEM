#  Speech Recording System (SPR)

A lightweight Python-based speech recording application that captures audio from the system microphone and saves it as a high-quality WAV file. This module is designed as the speech input component for AI and machine learning applications, including voice assistants, speech recognition systems, and conversational AI projects.

---

##  Overview

The Speech Recording System (SPR) records audio from the user's microphone using the `sounddevice` library and stores the recording in WAV format using `scipy`. It automatically creates the required output directory and provides a simple interface for capturing audio samples that can be used for speech-to-text, voice analysis, or chatbot applications.

---

##  Features

*  Real-time microphone audio recording
*  Saves recordings in standard WAV format
*  Automatically creates the output directory
*  Configurable recording duration and sample rate
*  Simple and lightweight Python implementation
*  Ready for integration with AI speech recognition models such as Whisper

---

##  Technologies Used

* Python 3.x
* SoundDevice
* SciPy
* NumPy

---

##  Project Structure

```text
Speech-Recording-System/
│
├── audio/
│   └── sample.wav
│
├── SPR.py
├── requirements.txt
└── README.md
```

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Speech-Recording-System.git
cd Speech-Recording-System
```

Install the required dependencies:

```bash
pip install sounddevice scipy numpy
```

---

##  Usage

Run the application:

```bash
python SPR.py
```

The program will:

1. Create the `audio` folder if it does not exist.
2. Record audio from the default microphone.
3. Save the recording as:

```text
audio/sample.wav
```

---

##  Configuration

You can customize the recording settings by modifying the following parameters in `SPR.py`:

| Parameter | Description                             |
| --------- | --------------------------------------- |
| `fs`      | Audio sampling rate (default: 44100 Hz) |
| `seconds` | Recording duration in seconds           |

---

##  Applications

* Speech Recognition
* Speech-to-Text Systems
* Voice Assistants
* AI Chatbots
* Voice Dataset Collection
* Audio Processing
* Machine Learning Projects

---

##  Future Enhancements

* Voice Activity Detection (VAD)
* Noise Reduction
* Multi-format Audio Export
* Real-time Audio Visualization
* Integration with Whisper Speech-to-Text
* Live Voice Chatbot Support

---

##  Author

*B datchana moorthi**

Artificial Intelligence & Machine Learning Enthusiast

---

##  License

This project is intended for educational and research purposes. Feel free to use and modify it for learning and academic projects.
