# Help Desk Management Expert System
### Experiment No. 06 — Artificial Intelligence Mini Project

---

## Aim
Implement a **Help Desk Management Expert System** using rule-based AI to diagnose
common IT problems and provide step-by-step solutions automatically.

---

## Project Components

- **knowledge_base.py** — Knowledge Base: all problems, diagnostic questions, and IF-ELSE rules
- **inference_engine.py** — Inference Engine: forward-chaining rule matcher
- **ui.py** — User Interface: complete Tkinter GUI
- **main.py** — Entry point that launches the application

---

## Supported Problem Categories (10 Total)

1. Internet Not Working
2. System Running Slow
3. Software / Application Issue
4. Login / Password Problem
5. Printer Not Working
6. Blue Screen / System Crash
7. Virus / Malware Suspected
8. Email Not Working
9. Hardware / Device Not Detected
10. No Sound / Audio Issue

---

## How to Run

**Requirements:** Python 3.8+ (tkinter is included with Python on Windows/macOS)

On Ubuntu/Linux run first:
```
sudo apt-get install python3-tk
```

**Steps:**
1. Extract the ZIP to a folder.
2. Open a terminal/command prompt in that folder.
3. Run:
```
python main.py
```
4. The GUI window will open.
5. Click a problem category from the left panel.
6. Answer each Yes/No diagnostic question.
7. Read the solution in the output box at the bottom.
8. Click **Reset / Home** to start a new session.

---

## How the Expert System Works

```
User selects a problem category
         |
         v
InferenceEngine loads questions for that category
         |
         v
GUI displays Question 1 --> User clicks Yes or No
         |
         v
... repeat for all questions in the category ...
         |
         v
InferenceEngine.infer() matches answers to rules (IF-ELSE)
         |
         v
First matching rule --> Solution displayed in output box
```

### Rule Matching Logic
- Each rule has CONDITIONS (a dict of key: expected_answer pairs).
- ALL conditions must match the collected answers (AND logic).
- Rules are evaluated in order — the FIRST match wins.
- The final rule in each problem has EMPTY conditions and serves as a default fallback.

---

## Sample Session

```
User selects: "Internet Not Working"

Q1: Is the router/modem powered ON with stable lights?  --> No

SOLUTION:
  Router/Modem Off or Unstable
  =========================================
  1. Turn the router OFF, wait 30 seconds, turn back ON.
  2. Check all cables (power + LAN/WAN) are firmly connected.
  3. Wait 2 minutes for the router to fully boot up.
  4. If the issue persists, contact your ISP helpline.
```

---

## Theory Summary

An **Expert System** is an AI program that simulates the decision-making ability of a human expert by extracting knowledge from a Knowledge Base and applying reasoning rules.

**Three main components (as per curriculum):**
- **Knowledge Base** — stores domain-specific facts and IF-ELSE rules
- **Inference Engine** — applies rules to user inputs using forward-chaining logic
- **User Interface** — allows the end-user to interact with the system

**This project uses forward chaining:**
Known facts (user answers) → apply matching rules → reach conclusion (solution).

---

## File Structure

```
HelpDeskExpertSystem/
    main.py              <- Entry point (run this)
    knowledge_base.py    <- Knowledge Base
    inference_engine.py  <- Inference Engine
    ui.py                <- GUI design
    requirements.txt     <- Dependencies (none external)
    README.md            <- This file
```

---

## Conclusion
This Help Desk Expert System demonstrates a working rule-based expert system with a clean
professional GUI, a well-structured knowledge base covering 10 problem domains, and a
forward-chaining inference engine — fulfilling all requirements of Experiment No. 06.
