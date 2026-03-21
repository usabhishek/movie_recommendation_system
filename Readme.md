# 🎬 Scalable Movie Recommendation System (ML + Streamlit)

A production-oriented **Movie Recommendation System** built using **collaborative filtering** and optimized for **performance and scalability**. The application is deployed using **Streamlit**, providing an interactive interface for real-time movie recommendations.

---

## 🚀 Key Highlights

* 🔍 Intelligent movie search with real-time filtering
* 🎯 Personalized recommendations using similarity-based ML
* ⚡ Optimized retrieval using efficient ranking techniques
* 🧠 Lazy-loaded models to reduce memory usage
* 📊 Built on large-scale MovieLens dataset

---

## 📊 Dataset Statistics

| Metric    |     Count |
| --------- | --------: |
| 👥 Users  |    48,496 |
| 🎬 Movies |     7,487 |
| ⭐ Ratings | 4,766,614 |

---

## 📂 Dataset Download

Due to size limitations, the dataset is hosted on Google Drive:

👉 **Download from here:**
https://drive.google.com/drive/folders/1OE2DGUk1WhsyzCrdgL-ruBU8B3Un2Dlh?usp=sharing

---

## 📁 Project Setup

After downloading, place the files in:

```id="tree1"
project-root/
│
├── data/
│   ├── raw/          ← ⬅️ place downloaded dataset here
│   └── processed/
│
├── notebooks/
├── src/
├── app/
```

⚠️ **Do NOT create the `models/` folder manually**
👉 It will be automatically created in the next step.

---

## 🧪 Notebook Pipeline (Run in Order)

### 1️⃣ Data Processing

```id="nb1"
notebooks/01_data_processing.ipynb
```

* Cleans raw dataset
* Generates processed dataset (`movies_processed.csv`)

---

### 2️⃣ Exploratory Data Analysis (EDA)

```id="nb2"
notebooks/02_eda.ipynb
```

* Dataset exploration
* Insights and distributions

---

### 3️⃣ Model Building & Serialization

```id="nb3"
notebooks/03_model.ipynb
```

* Builds similarity matrix
* Creates mappings (`title ↔ id`)
* ✅ Automatically creates `models/` folder
* Saves:

  * `movie_similarity.pkl`
  * `title_to_id.pkl`
  * `id_to_title.pkl`

---

## ▶️ Run Application

From project root:

```bash id="run1"
python -m streamlit run app/streamlit_app.py
```

---

## 🧠 System Architecture

### Recommendation Engine

* Collaborative Filtering
* Precomputed similarity matrix
* Optimized top-N retrieval (`argpartition` ready)
* Lazy loading of models (loaded only when needed)

### Application Layer

* Streamlit UI
* Cached dataset loading (`st.cache_data`)
* Efficient search with duplicate removal

---

## ⚙️ Tech Stack

* **Language:** Python
* **Libraries:**

  * NumPy
  * Pandas
  * Scikit-learn
  * SciPy
* **Frontend/UI:** Streamlit

---

## ⚡ Performance Optimizations

* ✅ Lazy loading of `.pkl` models (reduces memory usage)
* ✅ Cached dataset loading using `st.cache_data`
* ✅ Removed duplicate search results (`drop_duplicates`)
* ✅ Efficient similarity ranking

---

## 🚨 Engineering Challenges Solved

* Handling **large similarity matrices (MemoryError issues)**
* Fixing **NaN title errors (`float` issues in `.lower()`)**
* Eliminating **duplicate movie results in search**
* Resolving **Python module path issues in Streamlit**

---

## 🔮 Future Enhancements

* 🎥 Integrate movie posters (TMDB API)
* 🔎 Add fuzzy search (better matching)
* ⚡ Replace similarity matrix with **NearestNeighbors (memory efficient)**
* ☁️ Deploy on AWS / Render / GCP
* 📉 Model compression for lightweight inference

---

## 🤝 Contribution

Contributions, improvements, and suggestions are welcome.

---

## 👨‍💻 Author

**Abhishek Kashyap**
