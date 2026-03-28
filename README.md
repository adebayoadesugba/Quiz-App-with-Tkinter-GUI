# 🧠 Quiz App with Live API Questions (Python Tkinter + OOP)

A modern **Quiz Application with a graphical user interface** built using **Python, Tkinter, and Object-Oriented Programming (OOP)**.

This version of the app dynamically fetches **real-time quiz questions from an external API**, making every quiz session unique.

The app presents questions, allows users to answer using buttons, and provides **instant visual feedback** while tracking the score in real time.

---

## 🚀 Features

- 🌐 Fetches live questions from an API (Open Trivia Database)
- 🖥 Interactive GUI built with Tkinter
- ❓ Dynamic question display (changes every run)
- ✅ True/False answer buttons with images
- 🎯 Real-time score tracking
- 🎨 Visual feedback (green for correct, red for wrong)
- 🔄 Automatic question progression
- 🧠 HTML decoding for clean question text
- 🚫 Buttons disabled at quiz completion

---

## 🛠 Technologies Used

- Python 3
- Tkinter (GUI framework)
- Requests (API calls)
- Object-Oriented Programming (OOP)
- HTML module (text decoding)

---

## 📂 Project Structure

```bash
quiz-app/
│
├── main.py              # Entry point of the application
├── data.py              # Fetches questions from API
├── quiz_brain.py        # Quiz logic and scoring system
├── question_model.py    # Question class model
├── ui.py                # GUI interface (Tkinter)
│
├── images/
│   ├── true.png
│   └── false.png
│
└── README.md
```

---

## ⚙️ Requirements

Ensure Python is installed:

```bash
python --version
```

Install required library:

```bash
pip install requests
```

---

## 🚀 How to Run the Project

### Clone the Repository

```bash
git clone https://github.com/adebayoadesugba/quiz-app.git
```

### Navigate into the Folder

```bash
cd quiz-app
```

### Run the Application

```bash
python main.py
```

---

## 🌐 API Used

The app uses the **Open Trivia Database API**:

```
https://opentdb.com/api.php
```

### Parameters Used

```python
{
    "amount": 40,
    "type": "boolean"
}
```

- `amount`: Number of questions  
- `type`: True/False questions  

---

## 🎮 How to Use

1. Launch the app
2. Questions are automatically loaded from the API
3. Click:
   - ✅ **Right button** → for True
   - ❌ **Left button** → for False
4. The app gives instant feedback:
   - 🟢 Green → Correct  
   - 🔴 Red → Wrong  
5. The next question loads automatically
6. At the end, the quiz finishes and buttons are disabled

---

## 💡 How It Works

- `data.py`:
  - Fetches quiz data from API using `requests`
  - Converts JSON response into usable question data  

- `QuizBrain`:
  - Manages question flow
  - Validates answers
  - Tracks score  

- `QuizInterface`:
  - Handles UI rendering
  - Manages user interaction
  - Displays feedback  

---

## 🧩 Key Concepts Demonstrated

- API integration with Python (`requests`)
- JSON data handling
- Object-Oriented Programming (OOP)
- GUI development with Tkinter
- Event-driven programming
- Separation of concerns (logic vs UI)

---

## 🔮 Future Improvements

- Add multiple question categories
- Add difficulty levels (easy, medium, hard)
- Add timer per question
- Add score saving system
- Add leaderboard
- Improve UI with modern libraries (CustomTkinter)
- Add sound effects

---

## ⚠️ Notes

- Ensure image paths are correct:

```
images/true.png
images/false.png
```

- The API may return encoded characters (handled using `html.unescape`)

- Internet connection is required to fetch questions

---

## 👨‍💻 Author

**Adebayo Adesugba**

Full Stack Developer  
Python | JavaScript | React | Node.js | AI Development  

---

## ⭐ Support

If you like this project:

- ⭐ Star the repository  
- 🍴 Fork it  
- 🧑‍💻 Contribute  

---

## 📜 License

This project is open-source and available under the **MIT License**.
