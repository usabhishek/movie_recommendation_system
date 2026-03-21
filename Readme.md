# 🎬 Scalable Movie Recommendation System (ML + Streamlit)

A production-oriented **Movie Recommendation System** built using **collaborative filtering** and optimized for **performance and scalability**. The application is deployed using **Streamlit**, providing an interactive interface for real-time movie recommendations.

---

## 🚀 Key Highlights

* 🔍 Intelligent movie search with real-time filtering
* 🎯 Personalized recommendations using similarity-based ML
* ⚡ Optimized retrieval using efficient ranking techniques
* 📊 Built on large-scale MovieLens dataset

---

## 📊 Dataset Statistics

| Metric    |     Count |
| --------- | --------: |
| 👥 Users  |    48,496 |
| 🎬 Movies |     7,487 |
| ⭐ Ratings | 4,766,614 |

---

## 🧠 System Architecture

* **Recommendation Engine:**

  * Collaborative Filtering
  * Precomputed similarity matrix
  * Optimized top-N retrieval (argpartition-based)

* **Application Layer:**

  * Streamlit UI for interaction
  * Cached data & model loading for performance

---

## ⚙️ Tech Stack

* **Language:** Python
* **ML Libraries:**

  * NumPy
  * Pandas
  * Scikit-learn
  * SciPy
* **Frontend/UI:** Streamlit

---

## ▶️ Run Locally

```bash
python -m streamlit run app/streamlit_app.py
```

---

## ⚡ Performance Optimizations

* ✅ Replaced full sorting with **partial sorting (`argpartition`)**
* ✅ Cached model loading using `st.cache_resource`
* ✅ Cached dataset loading using `st.cache_data`
* ✅ Reduced redundant computations for faster inference

---

## 🚨 Engineering Challenges Solved

* Handling **large similarity matrices under memory constraints**
* Optimizing model loading for better performance
* Ensuring low-latency recommendations for real-time usage

---

## 🔮 Future Enhancements

* 🎥 Integrate movie posters (TMDB API)
* 🔎 Add fuzzy search (improved matching)
* ⚡ Replace similarity matrix with **NearestNeighbors (memory-efficient)**
* ☁️ Deploy on cloud (AWS / Render / GCP)
* 📉 Model compression for lightweight inference

---

## 🤝 Contribution

Contributions, improvements, and suggestions are welcome.

---

## 👨‍💻 Author

**Abhishek kashyap**

---
