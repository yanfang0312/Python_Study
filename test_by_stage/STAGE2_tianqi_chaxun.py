import requests

url = "https://wttr.in/Nanjing?format=j1"

resp = requests.get(url)
print(resp)

if resp.status_code != 200:
    print("查询失败，状态码：", resp.status_code)
    exit()

data = resp.json()
print(data)

current = data["current_condition"][0]
temp = current["temp_C"]
desc = current["weatherDesc"][0]["value"]

print(f"南京当前温度：{temp}°C，天气：{desc}")