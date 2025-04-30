import requests
import json
ngrok_url = "https://977d-2405-201-e024-7101-1800-7036-bf40-bfe6.ngrok-free.app"

endpoint = f"{ngrok_url}/api/tags"
payload = {
        "model":"deepseek-r1",
        "messages":{"role":"user","content":"Could you explain why the sky is blue?"}
}
response = requests.get(endpoint)
data = response.json()
print(data)