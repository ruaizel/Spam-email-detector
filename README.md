📧 Email Spam Detector
A simple and interactive web application that detects whether an email is Spam or Not Spam using Machine Learning techniques.

🚀 Features
  Detects spam emails instantly
  Simple and user-friendly web interface
  Uses Machine Learning (Naive Bayes / sklearn)
  Fast and lightweight
  
🛠️ Tech Stack
  Python
  Flask
  pandas
  scikit-learn
  HTML, CSS
  
📂 Project Structure
spam-detector/
│
├── app.pyw                # Main Flask application
├── emails.csv             # Dataset used for training
├── templates/
    └── index.html         # Frontend UI
    
⚙️ Installation
  Install Python (3.x)
  Install required libraries:
  pip install flask pandas scikit-learn
  
▶️ How to Run
  Simply double-click app.pyw
        OR
  Run using terminal:
    python app.pyw
    
🌐 Usage
After running, open your browser
Go to:
http://127.0.0.1:5001
Enter email text
Click "Check"
Result will show:
✅ Not Spam
❌ Spam
📊 Dataset Format

🧠 How It Works
  Loads dataset (emails.csv)
  Converts text into numerical features (using CountVectorizer / TF-IDF)
  Trains a Machine Learning model
  Predicts whether input email is spam or not
