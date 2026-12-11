import os
import requests

def verify(mail):
    try:
        api_key = os.getenv("ISITAREALEMAIL_KEY", "").strip()
        if not api_key:
            return None
        response = requests.get(
            "https://isitarealemail.com/api/email/validate",
            timeout=1.5,
            params={"email": mail},
            headers={"Authorization": "Bearer " + api_key},
        )
        try:
            data = response.json()
            status = data['status']
            if status == "valid":
                return "True"
            else:
                return None
        except:
            return None
    except:
        return None
