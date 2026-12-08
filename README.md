
# 🌐 Language Translation Tool

A web-based Language Translation Tool built using Python and Flask that allows users to translate text between multiple languages using the MyMemory Translation API.

## 📌 Project Overview

The Language Translation Tool provides a simple and user-friendly interface where users can enter text, select the source and target languages, and get translated results instantly.

This project was developed as part of **CodeAlpha Internship – Task 1**.

## ✨ Features

- Translate text between multiple languages.
- Select source and target languages.
- Swap source and target languages easily.
- Display translated text instantly.
- Copy translated text to the clipboard.
- Listen to translated text using text-to-speech.
- Simple and responsive user interface.
- Error handling for empty input and API connection issues.

## 🛠️ Technologies Used

- **Python** – Backend programming.
- **Flask** – Web application framework.
- **HTML5** – Webpage structure.
- **CSS3** – Styling and responsive design.
- **JavaScript** – Frontend functionality.
- **MyMemory Translation API** – Text translation service.

## 🌍 Supported Languages

The application currently includes:

- English
- Telugu
- Hindi
- Tamil
- Kannada
- Malayalam
- French
- Spanish
- German
- Italian
- Portuguese
- Japanese
- Korean
- Chinese (Simplified)
- Arabic
- Russian

## 📂 Project Structure

```text
CodeAlpha_LanguageTranslationTool/
│
└── codealpha_translation_tool/
    │
    ├── app.py
    ├── requirements.txt
    ├── README.md
    │
    └── templates/
        └── index.html
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/VarshiniEppa/CodeAlpha_LanguageTranslationTool.git
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_LanguageTranslationTool/codealpha_translation_tool
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit the following URL:

```text
http://127.0.0.1:5000
```

## 🔄 How It Works

1. Enter the text you want to translate.
2. Select the source language.
3. Select the target language.
4. Click the Translate button.
5. The application sends a request to the MyMemory Translation API.
6. The translated result is displayed on the webpage.
7. Copy or listen to the translated text if required.

## 🔗 API Used

**MyMemory Translation API**

The application uses the MyMemory API to translate text between languages.

API: https://mymemory.translated.net/

Basic usage does not require an API key. However, the service has usage limits and translation quality and availability may vary depending on the language pair.

## 🚀 Future Improvements

- Add automatic language detection.
- Support additional languages.
- Add speech-to-text functionality.
- Improve translation history management.
- Enhance the user interface.

## 👩‍💻 Author

**Eppa Varshini**

- GitHub: https://github.com/VarshiniEppa

## 📜 Internship

Developed as part of the **CodeAlpha Internship Program**.

---

⭐ If you find this project useful, consider giving this repository a star!
