# CodeAlpha Language Translation Tool

## Features
- Select source and target languages
- Translate entered text using the MyMemory Translation API
- Display the translated result
- Swap languages, copy the result, and listen using browser text-to-speech

## Run in VS Code (Windows)

1. Extract this ZIP and open the `codealpha_translation_tool` folder in VS Code.
2. Open the VS Code terminal.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Start the app:

   ```powershell
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

## API note
This starter project uses the MyMemory translation API, which does not require an API key for basic use. It has usage limits and may not support every language pair equally. For a production version, you can replace the API request in `app.py` with Google Cloud Translation or Microsoft Azure Translator credentials.
