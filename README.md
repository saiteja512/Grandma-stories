# Grandma Stories

**Grandma Stories** is a Streamlit-powered web app that shares interactive grandma-style stories with kids.  
The goal is to make learning fun and engaging through storytelling with AI.

---

## 🚀 Features
- 📖 AI-generated bedtime stories with a warm, grandma-like narration style.  
- 🎨 Simple and clean Streamlit UI.  
- 🧒 Child-friendly content for fun and learning.  
- ⚡ Runs locally or can be deployed to Streamlit Cloud, Hugging Face, or Docker.

---

## 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/soai-grandma-stories.git
cd soai-grandma-stories
```

Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

---

## 📂 Project Structure
```
grandma-stories/
│── app.py               # Main Streamlit app
│── requirements.txt     # Dependencies
│── README.md            # Project documentation
│── LICENSE              # License (AGPLv3)
│── .streamlit/          # Streamlit configuration files
```

---

## 🌍 Deployment

### Streamlit Cloud
1. Push this repo to GitHub.  
2. Go to [Streamlit Cloud](https://share.streamlit.io).  
3. Connect your repo and deploy.  

### Hugging Face Spaces
1. Create a new **Space** at [Hugging Face](https://huggingface.co/spaces).  
2. Select **Streamlit** as the SDK.  
3. Connect your GitHub repo.  
4. Hugging Face will auto-deploy your app.  

### Docker
```bash
docker build -t grandma-stories .
docker run -p 8501:8501 grandma-stories
```

---

## 🤝 Contributing
Contributions are welcome!  

Steps:
1. Fork the repo.  
2. Create a new branch (`feature-xyz`).  
3. Commit changes and open a PR.  

---

## 📜 License
This project is licensed under the **AGPLv3 License**.  
See the [LICENSE](LICENSE) file for details.

---

## 👤 Author
Created with ❤️ by **Saiteja9640**
