# Student Score Dashboard

FastAPI + Pandas + Seaborn + Plotly. Lọc theo lớp, KPI, biểu đồ phân phối, biểu đồ xếp loại, bảng điểm có tìm kiếm.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```
Dashboard `/`, Swagger `/docs`, API `/api/summary`, `/api/students`, lọc `/?class_name=CTK46A`.

Render: New > Blueprint (đọc `render.yaml`) hoặc Web Service với
build `pip install -r requirements.txt`, start `uvicorn main:app --host 0.0.0.0 --port $PORT`.
