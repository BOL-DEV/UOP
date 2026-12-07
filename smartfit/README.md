# SmartFit Decision-Making Assistant

Automated membership recommendation and pricing decision-making system.

---

## 📁 Project Structure

```text
C:\Users\User\Desktop\smartfit\
│
├── smartfit_assistant.py   # Primary CLI assistant (exact code from your assignment)
├── test_smartfit.py        # Automated test suite matching all screenshot test cases
├── smartfit_gui.py         # Modern Desktop Graphical User Interface (built with Tkinter)
├── run.bat                 # 1-Click launcher to run the CLI assistant in terminal
├── run_gui.bat             # 1-Click launcher to open the Desktop GUI window
└── README.md               # Documentation & test cases guide
```

---

## 🚀 How to Run

### Option 1: Terminal / Command Prompt
```bash
cd C:\Users\User\Desktop\smartfit
python smartfit_assistant.py
```
*(Or simply double-click `run.bat` on your desktop!)*

### Option 2: Run the Automated Test Cases
```bash
python test_smartfit.py
```
Runs all 4 test scenarios and outputs `All test cases passed successfully.`

### Option 3: Modern Desktop GUI Window
```bash
python smartfit_gui.py
```
*(Or simply double-click `run_gui.bat`!)*

---

## 🧪 Verified Test Cases

| Case | Age | Medical? | Plan | PT? | Expected Output / Logic |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Test 1** | `16` | `no` | `Premium` | - | Teen Fitness, Registration OK, $60/mo, **10% Youth discount** |
| **Test 2** | `45` | `yes` | `Premium` | - | Senior Wellness, **Medical clearance required**, $60/mo, **Free consultation recommended** |
| **Test 3** | `25` | `no` | `Basic` | `no` | Regular Fitness, Registration OK, $30/mo, **Consider upgrading to Premium** |
| **Test 4** | `35` | `maybe` | - | - | Regular Fitness, **Invalid input. Please enter 'yes' or 'no'.** |
