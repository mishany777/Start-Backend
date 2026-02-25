from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="START Employee API", version="1.0.0")

# CORS - ОБЯЗАТЕЛЬНО! Без этого Next.js не сможет обращаться к FastAPI
# Браузер блокирует запросы между разными портами (3000 -> 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "*" # Временно ставим звездочку для отладки (разрешает всё)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Описываем структуру данных сотрудника через Pydantic (встроено в FastAPI)
class Employee(BaseModel):
    name: str
    position: str
    department: str
    manager: str
    vacationDays: int
    nextVacation: str
    timeOff: int

# Наша временная "база данных" сотрудников
mock_db: dict[str, Employee] = {
    "27E4FC3E": Employee(
        name="Анисимов Михаил Евгеньевич",
        position="Програмный инженер",
        department="П-22 Отдел информационных технологий",
        manager="Смык Кирилл Александрович",
        vacationDays=14,
        nextVacation="с 15.08.2026",
        timeOff=2,
    ),
    "12345": Employee(
        name="Петрова Анна Сергеевна",
        position="Бухгалтер",
        department="Финансовый отдел",
        manager="Сидорова Елена Владимировна",
        vacationDays=28,
        nextVacation="с 01.10.2026",
        timeOff=0,
    ),
    "27DFB6DE": Employee(
        name="Вершинина Ольга Артемовна",
        position="Аналитик",
        department="П-22 Отдел информационных технологий",
        manager="Смык Кирилл Александрович",
        vacationDays=14,
        nextVacation="с 15.08.2026",
        timeOff=2,
    ),
}

# Корневой маршрут (проверка что сервер живой)
@app.get("/")
def root():
    return {"status": "Сервер запущен", "docs": "http://localhost:8000/docs"}

# Маршрут получения сотрудника по ID карты
@app.get("/employee/{rfid_id}", response_model=Employee)
def get_employee(rfid_id: str):
    employee = mock_db.get(rfid_id)
    if not employee:
        raise HTTPException(
            status_code=404, 
            detail=f"Сотрудник с картой {rfid_id} не найден"
        )
    return employee
