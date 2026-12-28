# PathForge AI — 5-Minute Faculty Mentor Demo Checklist

Use this guide for a smooth, high-impact demonstration of PathForge AI and its **4-View Switcher** to your faculty mentor.

---

## ⏱️ Pre-Demo Setup (Do 5 minutes before)

- [ ] Ensure `.env` exists with valid `SECRET_KEY` and `GROQ_API_KEY`.
- [ ] Run automated tests to verify clean state:
  ```bash
  pytest tests/test_all.py -v
  ```
  *(Expected: 19 passed, 0 failed).*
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
   > *"PathForge AI is an intelligent career roadmap platform. Rather than relying entirely on AI for every request, it uses a hybrid architecture: 48 expert-curated roadmaps across 16 careers for zero latency, an SQLite/PostgreSQL caching layer to prevent duplicate API costs, and Groq LLM integration (`openai/gpt-oss-20b` with automatic fallback to `qwen/qwen3.8-27b`) for novel career tracks."*

---

### Step 2: Instant Curated Roadmap & 4-View Switcher (2.5 minutes)
1. **Navigate:** Click **Generate Roadmap** in the sidebar.
2. **Input:** `Frontend Developer`, Level: `Beginner`, Duration: `3 months`, Study: `2 hours/day`.
3. **Click:** **Generate Roadmap** -> Loads instantly (*source: Curated*).
4. **Demo View 1: Journey View (DEFAULT — 30 seconds):**
   - Point out the vertical numbered levels joined by the gold dashed spine.
   - Show the **"📍 You are here"** active level badge and highlighted border on the first incomplete module.
   - Note the SVG circular progress ring displaying real-time % of sub-topics done.
   - Click a sub-topic chip (e.g., *Semantic HTML*) -> Side drawer slides in.
   - Mark it **Done** -> Status turns green, circular ring advances, header progress bar updates.
   - *What to say: "Journey view is structured like a game progression tree, giving learners a clear next step without overwhelming them."*
5. **Demo View 2: Map View (30 seconds):**
   - Click the **Map** tab -> View switches instantly with zero page reload.
   - Point out the central spine and smooth SVG cubic Bézier connector curves branching left and right.
   - Notice the node marked Done in Journey view is already green here: state is 100% unified.
   - *What to say: "Map view gives the big picture visual graph in the classic roadmap.sh style."*
6. **Demo View 3: Board View (30 seconds):**
   - Click the **Board** tab -> 3 Kanban columns: *Not Started*, *In Progress*, *Done*.
   - Point out how each card displays its parent topic pill, title, and time tag.
   - Click a card under *Not Started* -> Drawer opens -> Click **⏳ In Progress**.
   - Close drawer -> Card has moved dynamically to the *In Progress* column.
   - *What to say: "Board view provides an agile Kanban perspective for students who prefer task-oriented workflows. On mobile devices, columns stack neatly."*
7. **Demo View 4: Timeline View (30 seconds):**
   - Click the **Timeline** tab -> Interactive weekly Gantt chart.
   - Point out **"Estimated finish: [Date] (about N weeks in total)"**, calculating remaining work dynamically.
   - Change the **Study Pace** selector from `2h/day` to `4h/day` -> Durations rescale and the finish date pulls closer!
   - Highlight green completion fills inside each Gantt bar.
   - *What to say: "Timeline view turns the roadmap into a real schedule. By adjusting study hours per day, students see exactly when they will finish."*

---

### Step 3: Novel Career AI Generation & Smart Caching (1.5 minutes)
1. **Navigate:** Click **New Roadmap**.
2. **Input:** `Quantum Computing Engineer`, Level: `Beginner`, Duration: `4 months`.
3. **Click:** **Generate Roadmap** -> Generated via Groq AI in ~4 seconds (*source: AI Generated*).
4. **Show Smart Caching:**
   - Go to **New Roadmap** and type `Quantum Computing Engineer` with the same level again.
   - Click **Generate Roadmap** -> Loads **instantly** from SQLite cache with zero API calls.
5. **Trigger Confetti:**
   - On the roadmap, mark the remaining active nodes as **Done** until progress hits **100%**.
   - Canvas confetti fires across the screen.
6. **Show Export PDF:**
   - Click **Export PDF** -> Open downloaded PDF showing the hierarchical outline with time, links, and status badges.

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
