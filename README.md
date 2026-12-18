# Language Translation Tool

A web app that translates text between languages. Built for the CodeAlpha AI internship (Task 1).

## Features
- Enter text and choose source and target languages
- Translation through the deep-translator library (Google Translate)
- Translated text shown clearly on screen
- Copy button and text-to-speech (Listen) button
- Swap languages button
- Error messages for empty text and network problems

## Tech used
Python, Flask, HTML, CSS, JavaScript

## How to run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:8080

## How it works
The browser sends the text and languages to the Flask server (`/translate`). The server calls the translation service and returns the result, which the page displays.

## Notes
Text-to-speech depends on the voices installed on your device.