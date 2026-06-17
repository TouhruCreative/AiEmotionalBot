import os
import requests
from dotenv import load_dotenv
from edit_tasks import *
from context_manager import *

load_dotenv()
API_KEY = os.getenv("API_KEY")
MODEL = os.getenv("MODEL")
END_POINT = os.getenv("END_POINT")
NAME="USER"

def ask_ai(text):
    url = END_POINT
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
         "model": MODEL,
        "messages": [{"role": "user", "content": text}]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        result = response.json()

        if "error" in result:
            return f"Ошибка API: {result['error']['message']}"

        return result['choices'][0]['message']['content']

    except Exception as e:
        return f"Произошла непредвиденная ошибка: {e}"

def get_prompt_template(filename):
    with open(f"prompts/{filename}", "r", encoding="utf-8") as f:
        return f.read()

async def get_ai_response(INPUT_USER, USER_ID):
    if INPUT_USER.lower() == "clearhistory":
        clear_context()
        print("История очищена.")
        return
    
    add_to_context(USER_ID, "USER", INPUT_USER)

    # _mb_to_delete_tasks = ask_ai(get_prompt_template("AskAiForDeleteTasks.txt").format(
    #     list_tasks=get_all_tasks(),
    #     user_context=read_context(USER_ID),
    # ) )
    # if not("Нет" in  _mb_to_delete_tasks): 
    #     delete_tasks(_mb_to_delete_tasks)
    
    # _task = ask_ai(get_prompt_template("UpdateUsersTasks.txt").format(
    #     input_user_message=INPUT_USER,
    #     list_tasks=get_all_tasks(),
    # ) )
    # if not('Пробел' in _task):
    #     add_task(_task)

    # Ответ ИИ пользователю
    answer = ask_ai(get_prompt_template("MainPromptForMesseging.txt").format(
        input_user_message=INPUT_USER,
        user_context=read_context(USER_ID),
        list_tasks=get_all_tasks(),
    ) )

    add_to_context(USER_ID, "AI", answer) 

    return answer