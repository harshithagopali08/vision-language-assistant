# 🖼️ Vision Language Assistant

An AI-powered web application that generates natural language captions for uploaded images using the **BLIP (Bootstrapping Language-Image Pre-training)** Vision-Language Model from Hugging Face.

Built with **Streamlit**, the application allows users to upload an image, generate descriptive captions with different generation modes, and keep track of previously generated captions during the session.

---

## 📷 Demo

Upload an image and generate captions in three different modes:

- ⚡ Fast
- ⚖️ Balanced
- 🔍 Detailed

---

## ✨ Features

- 📤 Upload JPG, JPEG, and PNG images
- 🤖 AI-generated image captions using BLIP
- ⚡ Multiple caption generation modes
  - Fast
  - Balanced
  - Detailed
- 📊 Displays image properties
  - Width
  - Height
  - Image mode
  - File type
- 📝 Caption history for the current session
- 💻 Clean and responsive Streamlit interface

---

## 🛠️ Tech Stack

- Python
- Streamlit
- PyTorch
- Hugging Face Transformers
- BLIP Image Captioning Model
- Pillow

---

## 📁 Project Structure

```text
vision-language-assistant/
│
├── app.py              # Streamlit frontend
├── model.py            # BLIP model loading & caption generation
├── requirements.txt
├── README.md
├── sample.jpg          # Optional sample image
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/vision-language-assistant.git
```

Move into the project directory

```bash
cd vision-language-assistant
```

Create a virtual environment (recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🧠 How It Works

1. Upload an image.
2. The image is processed using the BLIP processor.
3. The BLIP captioning model generates a caption.
4. The generated caption is displayed.
5. Previous captions are stored in the session history.

---

## 📸 Generation Modes

| Mode | Description |
|------|-------------|
| ⚡ Fast | Faster inference with shorter captions |
| ⚖️ Balanced | Balanced speed and caption quality |
| 🔍 Detailed | More descriptive captions using additional beam search |

---

## 📦 Dependencies

- Streamlit
- PyTorch
- Transformers
- Pillow
- SentencePiece
- Accelerate

---

## 🚀 Future Improvements

- 🔍 Visual Question Answering (VQA)
- 📝 OCR Text Extraction
- 🌍 Caption Translation
- 🏷️ Automatic Image Tag Generation
- 🔊 Text-to-Speech for Captions
- 📥 Download Generated Captions
- 🖼️ Caption Variations
- 🌐 Deploy on Streamlit Community Cloud

---

## 📄 License

This project is intended for educational and learning purposes.

---

## 👩‍💻 Author

**Gopali Harshitha**

GitHub: https://github.com/harshithagopali08

LinkedIn: https://www.linkedin.com/in/gopali-harshitha-717402314/