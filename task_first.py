from queue import Queue
import uuid
import time

q = Queue()
last_process_time = time.time()

def generate_request():
    application_id = uuid.uuid4()
    application = f'{application_id}'
    q.put(application)
    return application

def process_request():
    if not q.empty():
        application = q.get()
        print(f"Обробляємо заявку {application}")
    else:
        return f'Черга пуста'
    
try:
    while True:
        app = generate_request()
        print(f'Заявка {app} додана до черги')
        time.sleep(1)

        current_time = time.time()

        if current_time - last_process_time >= 2:  
            process_request()
            last_process_time = current_time
except KeyboardInterrupt:
    print("Програму зупинено")



