import pandas as pd
import os

FILE_NAME = 'tasks.csv'

def get_all_tasks():
    """Возвращает все задачи в виде строки для ИИ."""
    if not os.path.exists(FILE_NAME):
        return "Список задач пуст (файл еще не создан)."
    
    try:
        # Проверяем размер файла. Если 0 байт - удаляем или обрабатываем как пустой
        if os.path.getsize(FILE_NAME) == 0:
            return "Список задач пуст (файл пуст)."

        df = pd.read_csv(FILE_NAME)
        
        if df.empty:
            return "Список задач пока пуст."
        
        # Превращаем таблицу в читаемый текст
        return df.to_string(index=False)
    
    except Exception as e:
        return f"Ошибка при чтении задач: {e}"

def add_task(task_text):
    print(str(task_text))
    if str(task_text) == "('Пробел',)":
        return "Задача пуста"
    """Добавляет задачу. Если файла нет или он пустой — создает с заголовками."""
    new_id = 1
    columns = ['id', 'task']
    
    if os.path.exists(FILE_NAME) and os.path.getsize(FILE_NAME) > 0:
        df = pd.read_csv(FILE_NAME)
        if not df.empty:
            new_id = df['id'].max() + 1
    else:
        # Если файла нет или он 0 байт, создаем пустой DataFrame с колонками
        df = pd.DataFrame(columns=columns)

    new_row = pd.DataFrame({'id': [new_id], 'task': [task_text]})
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    return f"Задача добавлена с ID {new_id}"

def delete_task(task_id):
    """Удаляет задачу по ID."""
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        return "Нечего удалять, файл пуст."

    try:
        df = pd.read_csv(FILE_NAME)
        task_id = int(task_id) # Убеждаемся, что ID - число
        
        if task_id in df['id'].values:
            df = df[df['id'] != task_id]
            df.to_csv(FILE_NAME, index=False)
            return f"Задача {task_id} удалена."
        else:
            return f"Задача с ID {task_id} не найдена."
    except Exception as e:
        return f"Ошибка при удалении: {e}"

def delete_tasks(task_ids):
    if not os.path.exists(FILE_NAME):
        print(f"Ошибка: Файл {FILE_NAME} не найден.")
        return

    # 2. Парсим target_ids (превращаем ввод в набор чисел)
    if isinstance(task_ids, str):
        target_ids = {
            int(i.strip()) for i in task_ids.split(',') 
            if i.strip().isdigit()
        }
    elif isinstance(task_ids, (list, set)):
        target_ids = {int(i) for i in task_ids}
    else:
        try:
            target_ids = {int(task_ids)}
        except (ValueError, TypeError):
            print("Ошибка: Некорректный формат ID")
            return

    if not target_ids:
        print("Список ID для удаления пуст.")
        return
    df = pd.read_csv(FILE_NAME)

    initial_count = len(df)
    df = df[~df['id'].isin(target_ids)]

    deleted_count = initial_count - len(df)

    if deleted_count > 0:
        df.to_csv(FILE_NAME, index=False)
        print(f"Успешно удалено из CSV: {deleted_count} задач.")
    else:
        print("В файле не найдено задач с указанными ID.")