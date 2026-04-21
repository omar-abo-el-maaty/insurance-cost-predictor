# Insurance Cost Predictor 💰

A Machine Learning API that predicts medical insurance charges based on personal and lifestyle information.  
The model is trained using multiple regression algorithms with GridSearchCV and deployed using **FastAPI** on **Hugging Face Spaces**.

---

## 🚀 Live Demo (API)

**Base URL**
```
https://omaraboelmaaty-insurance-cost-predictor.hf.space
```

**Prediction Endpoint**
```
POST /predict
```

---

## 📥 Input JSON Format

```json
{
  "age": 35,
  "sex": "male",
  "bmi": 28.5,
  "children": 2,
  "smoker": "no",
  "region": "northwest"
}
```

### Input Fields Description
| Field     | Type    | Description |
|----------|---------|-------------|
| age      | int     | Age of the person |
| sex      | string  | male / female |
| bmi      | float   | Body Mass Index |
| children | int     | Number of children |
| smoker   | string  | yes / no |
| region   | string  | northeast / northwest / southeast / southwest |

---

## 📤 Output JSON Format

```json
{
  "predicted_charges": 15957.23
}
```

---

## 🧪 Example cURL Request

```bash
curl -X POST \
  https://omaraboelmaaty-insurance-cost-predictor.hf.space/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 35,
    "sex": "male",
    "bmi": 28.5,
    "children": 2,
    "smoker": "no",
    "region": "northwest"
  }'
```

---

## 🧠 Model Details

- Multiple regression models tested
- Hyperparameter tuning using GridSearchCV
- Evaluation metrics: RMSE, MAE, R²
- Final model wrapped inside a scikit-learn Pipeline

---

## 📁 Project Structure

```
insurance-cost-predictor/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── pipeline.pkl
│   └── best_model.pkl
│
├── data/
│   └── insurance.csv
│
└── training/
    └── AI2_project_v2.py
```

---

## ⚙️ Run Locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

---

## 👨‍💻 Author

**Omar Mohamed Ahmed Abo Elmaaty**

GitHub: https://github.com/omaraboelmaaty  
Hugging Face: https://huggingface.co/omaraboelmaaty
