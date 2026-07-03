import requests

API_KEY = input("Gemini API açarını daxil et: ")

while True:
    sual = input("\nSən: ")

    if sual.lower() == "exit":
        break

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

    data = {
        "contents": [
            {
                "parts": [
                    {"text": sual}
                ]
            }
        ]
    }

    cavab = requests.post(url, json=data)

    if cavab.status_code == 200:
        netice = cavab.json()
        print("\nAI:", netice["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print(cavab.text)
