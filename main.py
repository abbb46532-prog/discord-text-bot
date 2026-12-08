import time
from pypresence import Presence

# 請把引號內的數字換成你自己的應用程式 ID (Client ID)
client_id = "1579924806252367995"

RPC = Presence(client_id)
RPC.connect()

print("Discord RPC 已經成功連線啟動！")

# 設定要顯示的狀態內容
RPC.update(
    state="正在摸魚中...",  # 下面的小字
    details="正在製作 Discord 機器人",  # 上面的大字
    large_image="你的大圖示名稱",  # 如果沒有設定圖片可以先不填或刪除這兩行
    start=int(time.time()),  # 顯示經過的時間
)

# 讓程式持續運行，維持狀態
while True:
  time.sleep(15)
