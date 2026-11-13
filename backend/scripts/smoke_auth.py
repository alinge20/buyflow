import sys
import time
import os
import json
import httpx

BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

def main():
    ts = int(time.time())
    email = f"smoke{ts}@example.com"
    password = "Abcd1234"
    name = "Smoke Test"

    print(f"[smoke] Base URL: {BASE_URL}")
    print(f"[smoke] Registering {email}...")
    try:
        r = httpx.post(f"{BASE_URL}/auth/register", json={"name": name, "email": email, "password": password}, timeout=10)
        if r.status_code == 201:
            print("[smoke] Register OK:", r.json())
        elif r.status_code == 400:
            print("[smoke] Register skipped (likely exists):", r.text)
        else:
            print("[smoke] Register unexpected:", r.status_code, r.text)
            sys.exit(2)
    except Exception as e:
        print("[smoke] Register error:", e)
        sys.exit(2)

    print("[smoke] Logging in...")
    try:
        r = httpx.post(f"{BASE_URL}/auth/login", json={"email": email, "password": password}, timeout=10)
        if r.status_code != 200:
            print("[smoke] Login failed:", r.status_code, r.text)
            sys.exit(3)
        data = r.json()
        token = data.get("access_token")
        if not token:
            print("[smoke] No access_token in response:", json.dumps(data))
            sys.exit(3)
        print("[smoke] Login OK. Token prefix:", token[:20] + "...", "length:", len(token))
    except Exception as e:
        print("[smoke] Login error:", e)
        sys.exit(3)

    print("[smoke] Calling /usuarios/me...")
    try:
        r = httpx.get(f"{BASE_URL}/usuarios/me", headers={"Authorization": f"Bearer {token}"}, timeout=10)
        if r.status_code != 200:
            print("[smoke] /usuarios/me failed:", r.status_code, r.text)
            sys.exit(4)
        print("[smoke] /usuarios/me OK:", r.json())
    except Exception as e:
        print("[smoke] /usuarios/me error:", e)
        sys.exit(4)

    print("[smoke] SUCCESS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
