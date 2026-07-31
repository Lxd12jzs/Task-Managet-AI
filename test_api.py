import httpx
import os

BASE = "http://localhost:8000"

def test_full_flow():
    
    
    client = httpx.Client(timeout=50.0)
    
    # ========== 1. POST /tasks ==========
    print("=== 1. Создаём задачу ===")
    r = client.post(f"{BASE}/tasks", json={
        "title": "Выучить SQL",
        "description": "Для проекта task-manager"
    })
    print(f"Status: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200, f"Ожидался 200, получен {r.status_code}"
    data = r.json()
    assert "id" in data, "В ответе нет id"
    task_id = data["id"]
    print(f"✅ Создана задача с id={task_id}\n")
    
    # ========== 2. POST /tasks (вторая) ==========
    print("=== 2. Создаём вторую задачу ===")
    r = client.post(f"{BASE}/tasks", json={
        "title": "Купить молоко",
        "description": ""
    })
    print(f"Status: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    print("✅ Вторая задача создана\n")
    
    # ========== 3. GET /tasks ==========
    print("=== 3. Список всех задач ===")
    r = client.get(f"{BASE}/tasks")
    print(f"Status: {r.status_code}")
    tasks = r.json()
    print(f"Количество задач: {len(tasks)}")
    for t in tasks:
        print(f"  - {t['id']}: {t['title']} (priority={t.get('priority')}, done={t.get('done')})")
    assert len(tasks) == 2, f"Ожидалось 2 задачи, получено {len(tasks)}"
    print("✅ Список задач получен\n")
    
    # ========== 4. GET /tasks/{id} ==========
    print(f"=== 4. Получаем задачу {task_id} ===")
    r = client.get(f"{BASE}/tasks/{task_id}")
    print(f"Status: {r.status_code}")
    print(f"Response: {r.json()}")
    assert r.status_code == 200
    assert r.json()["title"] == "Выучить SQL"
    print("✅ Задача получена\n")
    
    # ========== 5. GET /tasks/{id} — несуществующая ==========
    print("=== 5. Запрашиваем несуществующую задачу ===")
    r = client.get(f"{BASE}/tasks/99999")
    print(f"Status: {r.status_code}")
    print(f"Response: {r.json()}")
    print("✅ Обработка отсутствующей задачи работает\n")
    
    # ========== 6. Объясняем задачу через AI (ДО удаления!) ==========
    print(f"=== 6. Объясняем задачу {task_id} через AI ===")
    r = client.post(f"{BASE}/tasks/{task_id}/explain")
    print(f"Status: {r.status_code}")
    print(f"Response: {r.json()}")
    assert "explanation" in r.json()
    print("✅ AI-объяснение получено\n")

    # ========== 7. DELETE /tasks/{id} ==========
    print(f"=== 7. Удаляем задачу {task_id} ===")
    r = client.delete(f"{BASE}/tasks/{task_id}")
    tasks = r.json()
    print(f"Осталось задач: {len(tasks)}")
    assert len(tasks) == 1, f"Ожидалась 1 задача, осталось {len(tasks)}"
    print("✅ Удаление подтверждено\n")

    
    client.close()
    print("=" * 40)
    print("ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
    print("=" * 40)

if __name__ == "__main__":
    test_full_flow()