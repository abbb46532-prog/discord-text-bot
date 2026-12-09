import os
import threading
import time
from flask import Flask
from pypresence import Presence

# 1. 建立一個極簡的網頁伺服器讓 Render 誤以為它是網站
app = Flask('')


@app.route('/')
def home():
  return 'I am alive!'


def run_web():
  port = int(os.environ.get('PORT', 8080))
  app.run(host='0.0.0.0', port=port)


# 用背景執行緒跑網頁
t = threading.Thread(target=run_web)
t.start()

# 2. Discord RPC 狀態連線
client_id = '1579924806252367995'
RPC = Presence(client_id)
RPC.connect()

print('Discord RPC 已經成功連線啟動！')

RPC.update(
    state='正在摸魚中...',
    details='正在製作 Discord 機器人',
    start=int(time.time()),
)

while True:
  time.sleep(15)
