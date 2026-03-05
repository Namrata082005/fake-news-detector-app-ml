# 📰 Fake News Detection – ML Deployment with Flask

_Detecting whether a news article is Fake or Real using a machine learning model deployed as a web application._

---

## 📌 Table of Contents

- <a href="#overview">Overview</a>

- <a href="#project-goal">Project Goal</a>

- <a href="#dataset">Dataset</a>

- <a href="#tools--technologies">Tools & Technologies</a>

- <a href="#project-structure">Project Structure</a>

- <a href="#data-preparation">Data Preparation</a>

- <a href="#model-training">Model Training</a>

- <a href="#features">Key Features</a>

- <a href="#web-interface">Web Interface</a>

- <a href="#how-to-run">How to Run This Project</a>

- <a href="#future-improvements">Future Improvements</a>

- <a href="#author">Author & Contact</a>

---

<h2 id="overview">Overview</h2>

This project is a simple web application that detects whether a news article is **Fake or Real** using a trained machine learning model.  
The user enters a news headline or short text, and the system predicts the authenticity of the news.

The project demonstrates a basic **Machine Learning deployment using Flask** where a trained model is connected to a web interface.

---

<h2 id="project-goal">Project Goal</h2>

Fake news spreads very quickly through social media and online platforms. It can mislead people and create confusion.

The goal of this project is to:

- Build a machine learning model that can classify news as **Fake or Real**
- Convert news text into numerical features using **TF-IDF Vectorizer**
- Deploy the trained model using **Flask**
- Create a simple and user-friendly web interface for prediction

---

<h2 id="dataset">Dataset</h2>

The dataset used for training the model is taken from **Kaggle**.

Dataset contains:

- **Title / Text of the news**
- **Label (Fake or Real)**

The model learns patterns in the text to classify whether the news is fake or genuine.

---

<h2 id="tools--technologies">Tools & Technologies</h2>

- Python  
- Flask  
- Scikit-learn  
- Pandas & NumPy  
- HTML / CSS  
- Pickle  
- GitHub

---

<h2 id="project-structure">Project Structure</h2>

```
fake_news_project
│
├── README.md
├── app.py
├── model.pkl
├── vectorizer.pkl
│
└── templates
      └── home.html
```

- **app.py** → Flask backend application  
- **model.pkl** → Trained machine learning model  
- **vectorizer.pkl** → TF-IDF vectorizer used during training  
- **home.html** → Web interface for user input  

---

<h2 id="data-preparation">Data Preparation</h2>

Steps used during model training:

- Text cleaning and preprocessing  
- Removing unnecessary characters and symbols  
- Converting text into numerical features using **TF-IDF Vectorization**

These features are then used to train the classification model.

---

<h2 id="model-training">Model Training</h2>

The model is trained using machine learning classification algorithms.

Algorithms used:

- Logistic Regression  
- Support Vector Machine (SVM)  
- Random Forest  

After training, the best model is saved using **Pickle** and used in the Flask application for prediction.

---

<h2 id="features">Key Features</h2>

1. Enter a **news headline or short text**
2. The text is converted into numerical form using **TF-IDF**
3. The machine learning model predicts whether the news is **Fake or Real**
4. The prediction result is displayed instantly on the web page

---

<h2 id="web-interface">Web Interface</h2>

The project includes a simple web interface built with **HTML and CSS**.

Features of the interface:

- Text input area for news headline
- Predict button
- Display of prediction result
- Clean and simple UI design

The Flask backend connects the interface with the trained ML model.

---

<h2 id="how-to-run">How to Run This Project</h2>

Clone the repository:

```
git clone https://github.com/yourusername/fake-news-detection.git
```

Install required libraries:

```
pip install flask scikit-learn pandas numpy
```

Run the Flask application:

```
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

Enter news text and check whether it is **Fake or Real**.

---

<h2 id="future-improvements">Future Improvements</h2>

1. Improve model accuracy with more data
2. Add support for longer news articles
3. Deploy the application online
4. Improve UI design
5. Add probability scores for predictions

---

<h2 id="author">Author & Contact</h2>

Name: **Namrata Pokharkar**

📧 Email: namratapokharkar20@gmail.com  

🔗 LinkedIn:  
www.linkedin.com/in/namrata-pokharkar-862a55288
