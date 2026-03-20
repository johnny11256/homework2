import requests
import sqlite3
import os
import random
from flask import Flask, render_template

app = Flask(__name__)
DB_FILE = "Database/test.db"

# 確保資料庫資料夾存在
os.makedirs("Database", exist_ok=True)

def init_db():
    """初始化資料庫，如果 test.db 不存在會自動建立"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    # 建立一個表來儲存遇過的寶可夢紀錄
    cursor.execute('''CREATE TABLE IF NOT EXISTS pokemon_history 
                      (id INTEGER, name TEXT, height INTEGER, weight INTEGER)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    # 1. 從 PokeAPI 隨機抓取一隻寶可夢 (1-1010 號)
    poke_id = random.randint(1, 1010)
    url = f"https://pokeapi.co/api/v2/pokemon/{poke_id}"
    res = requests.get(url).json()
    
    # 2. 提取至少 3 個變數 (這裡用了 ID, 名字, 圖片, 身高, 體重)
    data = {
        "id": res["id"],
        "name": res["name"],
        "img": res["sprites"]["front_default"],
        "height": res["height"],
        "weight": res["weight"]
    }
    
    # 3. 將資料存入 Database/test.db
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO pokemon_history VALUES (?, ?, ?, ?)", 
                   (data["id"], data["name"], data["height"], data["weight"]))
    conn.commit()
    conn.close()
    
    # 4. 把資料送到網頁 HTML
    return render_template("index.html", **data)

if __name__ == "__main__":
    init_db()
    print("--- 寶可夢網頁伺服器已啟動 ---")
    print("請在瀏覽器輸入: http://127.0.0.1:5000")
    app.run(debug=True)