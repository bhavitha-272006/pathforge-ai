# test_groq.py
# Run this file directly to test if Groq is working:
#   python test_groq.py

import os
import sys
import json
import re
from dotenv import load_dotenv

# Ensure safe output on Windows terminals regardless of active code page
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

load_dotenv()

print("=" * 50)
print("STEP 1 - Checking .env file")
print("=" * 50)

api_key = os.environ.get("GROQ_API_KEY", "")

if not api_key:
    print("[FAIL] GROQ_API_KEY not found!")
    print("   Fix: Make sure your .env file exists in THIS folder")
    print("   and contains:  GROQ_API_KEY=gsk_xxxxxxxxxxxx")
    sys.exit(1)
elif api_key == "paste_your_groq_key_here":
    print("[FAIL] You forgot to replace the placeholder!")
    print("   Fix: Open .env and replace 'paste_your_groq_key_here'")
    print("   with your actual key from https://console.groq.com")
    sys.exit(1)
else:
    print(f"[OK] API key found: {api_key[:8]}{'*' * 20}")

print()
print("=" * 50)
print("STEP 2 - Testing Groq import")
print("=" * 50)

try:
    from groq import Groq
    print("[OK] groq package installed")
except ImportError:
    print("[FAIL] groq not installed!")
    print("   Fix: Run this command:  pip install groq")
    sys.exit(1)

print()
print("=" * 50)
print("STEP 3 - Calling Groq API for 'Cloud Computing'")
print("=" * 50)

# Default model is openai/gpt-oss-20b (official replacement for retired llama-3.1-8b-instant)
primary_model = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")
candidates = [primary_model] + [m for m in ["openai/gpt-oss-20b", "qwen/qwen3.8-27b", "openai/gpt-oss-120b"] if m != primary_model]

success = False
for model_name in candidates:
    print(f"\n[INFO] Testing model: {model_name}...")
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant. Return ONLY valid JSON, nothing else."
                },
                {
                    "role": "user",
                    "content": (
                        "Generate a learning roadmap JSON for Cloud Computing beginner level. "
                        "Estimate each topic's time from its content assuming 2 hours of study per day. "
                        "Do not include an overall duration or daily pace.\n"
                        "Return ONLY this JSON structure, no other text:\n"
                        '{"goal":"Cloud Computing","level":"Beginner","source":"ai","skills":[{"name":"skill name",'
                        '"duration":"1 week","topics":["t1","t2"],"tasks":["task1"],'
                        '"resources":[{"title":"name","url":"https://example.com"}]}]}'
                    )
                }
            ],
            temperature=0.3,
            max_tokens=4000,
            reasoning_effort="low",
            response_format={"type": "json_object"},
        )

        raw = response.choices[0].message.content or ""
        if not raw.strip():
            print(f"[FAIL] Empty response from {model_name}")
            continue
        print("[OK] Groq responded!")

        # Clean JSON
        cleaned = raw.strip()
        cleaned = re.sub(r'^```(?:json)?\s*', '', cleaned)
        cleaned = re.sub(r'\s*```$', '', cleaned)
        cleaned = cleaned.strip()
        match = re.search(r'\{.*\}', cleaned, re.DOTALL)
        if match:
            cleaned = match.group(0)

        data = json.loads(cleaned)
        print("[OK] JSON parsed successfully!")
        print(f"   Goal:   {data.get('goal', data.get('career'))}")
        print(f"   Topics: {len(data.get('skills', data.get('nodes', [])))}")
        print(f"\n[SUCCESS] Model '{model_name}' works! Groq AI generation is ready.")
        success = True
        break

    except json.JSONDecodeError as e:
        print(f"[FAIL] JSON parse failed on {model_name}: {e}")
        continue
    except Exception as e:
        err = str(e)
        print(f"[FAIL] Call failed on {model_name}: {err[:80]}")
        if any(k in err.lower() for k in ["not found", "404", "decommissioned", "not exist"]):
            print(f"   -> Model '{model_name}' not available on this key, trying next fallback...")
            continue
        break

if not success:
    print("\n[SUMMARY] All candidate models failed or could not be contacted.")
