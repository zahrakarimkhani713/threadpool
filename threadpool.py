from concurrent.futures import ThreadPoolExecutor
import sqlite3
import threading

lock = threading.Lock()

data_list = [f"this is the {i}th term" for i in range(100)]

def save_to_db(item):
    with lock:  
        conn = sqlite3.connect("my_database.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                value TEXT
            )
        """)
        cursor.execute("INSERT INTO items (value) VALUES (?)", (item,))
        conn.commit()
        conn.close()
    return f"Saved item: {item}"

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=10) as executor:

        # first solution :
        results = executor.map(save_to_db, data_list)
        for r in results:
            print(r)
        # second solution :
        # futures = [executor.submit(save_to_db, i) for i in data_list]
        # for future in futures:
        #     result = future.result()
        #     print(result)
    


