import requests

API_URL = "https://api.pagamentos.com"

API_KEY = "sk_live_51H8sdf9sdf87sdf"  # 🔥 credencial exposta

def enviar_pagamento(valor):
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }
    response = requests.post(API_URL, json={"valor": valor}, headers=headers)
    return response.status_code

if __name__ == "__main__":
    print(enviar_pagamento(100))
