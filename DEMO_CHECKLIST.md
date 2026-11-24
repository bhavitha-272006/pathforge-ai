# PathForge AI — 5-Minute Faculty Mentor Demo Checklist

Use this guide for a smooth, high-impact demonstration of PathForge AI to your faculty mentor.

---

## ⏱️ Pre-Demo Setup (Do 5 minutes before)

- [ ] Ensure `.env` exists with valid `SECRET_KEY` and `GROQ_API_KEY`.
- [ ] Run automated tests to verify clean state:
  ```bash
  pytest tests/test_all.py -v
  ```
  *(Expected: 16 passed, 0 failed).*
- [ ] Start the local server:
  ```bash
  python app.py
  ```
- [ ] Open your browser at `http://127.0.0.1:5000`.

---

## 🚀 5-Minute Demo Walkthrough

### Step 1: Login & Architecture Overview (1 minute)
1. **Show:** Landing page & click **Login**.
2. **Log in:** With an existing demo account (e.g. `alice@test.com` / `Secret123!`) or quickly register.
3. **What to say:**
   > *"PathForge AI is an intelligent career roadmap generator. Rather than relying entirely on AI for every request, it uses a hybrid architecture: 48 expert-curated roadmaps across 16 careers for zero latency, an SQLite/PostgreSQL caching layer to prevent duplicate API costs, and Groq LLM integration (`openai/gpt-oss-20b` with automatic fallback to `qwen/qwen3.8-27b`) for novel career tracks."*

---

### Step 2: Instant Curated Roadmap #1 — Frontend Developer (1.5 minutes)
1. **Navigate:** Click **Generate Roadmap** in the sidebar.
2. **Input:**
   - Career Goal: `Frontend Developer`
   - Level: `Beginner`
   - Duration: `3 months`
   - Daily Study: `2 hours/day`
3. **Click:** **Generate Roadmap**.
4. **Result:** Loads instantly (*source: Curated*).
5. **Demonstrate Interactive Canvas:**
   - Scroll through the 920px roadmap canvas with gold spine and SVG cubic Bézier connector lines.
   - Click a main node (e.g., *HTML Basics*) -> The side drawer slides open with metadata, description, and vetted HTTPS tutorial links.
   - Click **Done** on the node -> Status turns green (`#2e9e6b`), top progress percentage recalculates immediately.
   - Click **In Progress** on a sub-node -> Amber badge updates.
   - Click **Skip** on another node -> Excluded from progress denominator.
   - Press **Escape** on the keyboard -> Drawer closes smoothly.
6. **What to say:**
   > *"The roadmap canvas is built in pure vanilla JavaScript and SVG, avoiding heavyweight dependencies. Each node has a persistent status stored in the database. When a student marks a node skipped, it automatically adjusts the completion denominator."*

---

### Step 3: Instant Curated Roadmap #2 — Cloud Engineer (1 minute)
1. **Navigate:** Click **New Roadmap**.
2. **Input:** `Cloud Engineer`, Level: `Intermediate`, Duration: `4 months`.
3. **Result:** Instant load (*curated track*).
4. **Showcase Context-Aware AI Chat:**
   - Click on the node *Containerization & Docker*.
   - In the drawer, click **"Ask AI about this topic"**.
   - The floating chat assistant opens with the node title prefilled as context.
   - Press Enter -> The assistant explains Docker concepts tailored to their roadmap level.
5. **Showcase PDF Export:**
   - Click **Export PDF**.
   - Open downloaded PDF -> Note clean hierarchy, estimated study hours, clickable links, and status badges.
6. **What to say:**
   > *"The PDF builder uses ReportLab to create an ordered outline reflecting exact real-time progress. The AI chat widget is context-aware: it knows what roadmap the student is viewing and what skills remain."*

---

### Step 4: Novel Career AI Generation — Quantum Computing Engineer (1.5 minutes)
1. **Navigate:** Click **New Roadmap**.
2. **Input:** `Quantum Computing Engineer`, Level: `Beginner`, Duration: `4 months`.
3. **Click:** **Generate Roadmap**.
4. **Result:** Generated via Groq AI in ~4-6 seconds (*source: AI Generated*).
5. **Show Smart Caching:**
   - Go to **New Roadmap** and type `Quantum Computing Engineer` with the same level again.
   - Click **Generate Roadmap** -> Loads **instantly** from SQLite cache with zero API calls.
6. **Trigger Confetti:**
   - On the roadmap, mark the remaining active nodes as **Done** until progress hits **100%**.
   - Canvas confetti fires across the screen.
7. **What to say:**
   > *"For novel or emerging fields not in our curated database, PathForge uses Groq's high-speed inference engine. Responses are strictly validated and cached permanently. If another user requests the same career, it loads instantaneously without incurring API latency or costs."*

---

## 🛡️ Fallback Plans (If Something Fails)

### 1. If Groq API is slow, rate-limited, or network fails:
- **Demonstrate curated roadmaps:** Switch immediately to any of the 16 curated tracks (e.g., *DevOps, Cybersecurity, Machine Learning, Mobile Developer*). They work 100% offline without any API keys.
- **What to say:**
  > *"Because real-world LLM APIs can experience rate limits or network outages, PathForge's offline-first architecture ensures that core curated careers continue working seamlessly without internet connectivity."*

### 2. If form values are cleared during an AI error:
- PathForge automatically preserves form inputs via session prefill (`session["generate_prefill"]`). Point out that students never lose their entered duration, level, or career name.

### 3. If SMTP Email is tested without credentials:
- Clicking "Email PDF" will display a clear, non-crashing banner: *"SMTP credentials not configured. Please set MAIL_EMAIL and MAIL_PASSWORD in your .env file."*
- **What to say:**
  > *"Email notification is an optional asynchronous module. If credentials are not present, the system provides a safe error message without breaking the user experience."*
