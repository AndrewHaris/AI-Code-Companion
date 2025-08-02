import requests

session_id = None

print("Submit your code snippet (type 'exit' to quit):")

while True:
    code = input("Code> ")
    if code.lower() == "exit":
        break
    lang = input("Language> ")

    resp = requests.post("http://localhost:8000/analyze", json={
        "session_id": session_id,
        "code": code,
        "language": lang
    })
    data = resp.json()
    session_id = data["session_id"]
    print(f"Feedback: {data['feedback']}")
    if data["suggestions"]:
        print("Suggestions:")
        for s in data["suggestions"]:
            print(f" - {s}")
