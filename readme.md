# 🤖 DeepSeek Chatbot with Streamlit

A simple **Streamlit-based chatbot** powered by **DeepSeek models via OpenRouter**.  
This project provides a clean chat interface where users can interact with DeepSeek in real-time, with a **typing animation** and a **spinner indicator** for a natural experience.

---

## ✨ Features

- 🔒 **Secure API key management** using Streamlit Secrets (never expose keys in GitHub).
- 💬 **Chat-style UI** using `st.chat_message`.
- 🧠 **Conversation memory** with `st.session_state`.
- ⌨️ **Typing animation** that streams responses character by character.
- ⏳ **Spinner (`Thinking...`)** while the model is processing.
- ☁️ **Deployable directly on Streamlit Cloud**.

---

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) – for the web interface.
- [OpenAI Python SDK](https://pypi.org/project/openai/) – for calling OpenRouter’s DeepSeek API.
- [DeepSeek Models](https://openrouter.ai/models/deepseek) – chat & reasoning LLMs.
- [OpenRouter](https://openrouter.ai/) – unified API gateway for models.

---

## 🚀 Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/deepseek-chatbot.git
   cd deepseek-chatbot
   ```
2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   venv\Scripts\activate      # Windows
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
5. **Add your API key locally**
   ```bash
   OPENROUTER_API_KEY = "your_openrouter_api_key_here"
   ```
6. **Run the app**
   ```bash
   streamlit run app.py
   ```

## 🌐 Deployment on Streamlit Cloud

1. Push your code to GitHub.

2. Go to Streamlit Cloud.

3. Deploy your repo.

4. In your project → Settings → Secrets, add:
   ```bash
       OPENROUTER_API_KEY = "your_openrouter_api_key_here"
   ```
5. Done 🎉 Your chatbot is live!

## 🔗 Live Demo

👉 [Click here to try it out on Streamlit](https://devraaz-handwritten-digit-classifier.streamlit.app/)

---

## 💻 GitHub Repo

🔗 [View Full Source Code on GitHub](https://github.com/Devraaz/Handwritten-Digit-Classifier)

## 🙋‍♂️ Author

Made with ❤️ by [Devraj Dora](https://github.com/devraaz)
