🎬 Divya Movie Recommendation with Sentiment Analysis

📌 Overview

This project is a machine learning-based Divya movie recommendation that suggests similar movies based on user input. It uses content-based filtering with cosine similarity to find movies with similar characteristics. The system works entirely offline using a pre-built dataset, making it simple and beginner-friendly.

---

🚀 Features

- 🔍 Search for any movie in our database
- 🎯 Get similar movie recommendations using AI
- 🌐 Clean, modern web interface
- 📱 Responsive design that works on all devices
- ⚡ Fast and lightweight - no external API dependencies
- 🎨 Beautiful UI with smooth animations

---

🧠 Technologies Used

- Python (Flask web framework)
- Pandas (Data processing)
- Scikit-learn (Machine learning for recommendations)
- Bootstrap 5 (Modern responsive UI)
- Font Awesome (Beautiful icons)
- HTML/CSS/JavaScript (Frontend)

---

⚙️ How It Works

1. **Content-Based Filtering**: Uses movie metadata (genres, cast, director) to create feature vectors
2. **Cosine Similarity**: Calculates similarity scores between movies
3. **Recommendation Engine**: Returns top 6 most similar movies
4. **Case-Insensitive Search**: Works regardless of capitalization

---

💻 How to Run

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```
4. Open in browser:
   ```
   http://127.0.0.1:5000
   ```

---

📊 Dataset

The system uses a curated dataset of movies with the following information:
- Movie titles
- Genres
- Cast (actors)
- Directors
- Combined features for similarity matching

---

🎯 Usage

1. Enter a movie name in the search box
2. Click "Get Recommendations" or press Enter
3. View the recommended movies
4. Click on any recommended movie to get more suggestions

---

👩‍💻 Author

Made with ❤️ by Divya