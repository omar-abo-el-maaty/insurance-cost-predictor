# Insurance Cost Predictor 💰

A Machine Learning API that predicts medical insurance charges based on personal and lifestyle information.
The model is trained using multiple regression algorithms with GridSearchCV and deployed using **FastAPI**.

---

## 📥 Input JSON Format

```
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

| Field    | Type   | Description                                   |
| -------- | ------ | --------------------------------------------- |
| age      | int    | Age of the person                             |
| sex      | string | male / female                                 |
| bmi      | float  | Body Mass Index                               |
| children | int    | Number of children                            |
| smoker   | string | yes / no                                      |
| region   | string | northeast / northwest / southeast / southwest |

---

## 📤 Output JSON Format

```
{
  "predicted_charges": 15957.23
}
```

---

## ⚙️ Run Locally

```
pip install -r requirements.txt
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`.

---

## 🧪 Example cURL Request

```
curl -X POST \
  http://localhost:8000/predict \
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
├── AI2 Project_v2.ipynb
│
├── models/
│   ├── pipeline.pkl
│   └── best_model.pkl
│
└── data/
    └── insurance.csv
```

---

## 👨‍💻 Author

**Omar Mohamed Ahmed Abo Elmaaty**

- GitHub: https://github.com/omar-abo-el-maaty
- Hugging Face: https://huggingface.co/omaraboelmaaty
