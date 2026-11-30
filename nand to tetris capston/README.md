# Capstone Project: Make the Computer Draw a Box
**Nand to Tetris – I (ETCCNT301)**  
**School of Engineering & Technology, K.R. Mangalam University**  
**Course Faculty:** Prof. Shyam Adamya  
**Student Name:** Rajiv Jadon  
**Roll Number:** 2501010174  
**Personal Number (K):** 74 (Last two digits of Roll No)  

---

## 📌 Project Overview

This capstone project implements the complete Hack computer platform across three foundational layers:
1. **Part A (Hardware Layer):** HDL implementations of `Memory.hdl`, `CPU.hdl`, and top-level `Computer.hdl`.
2. **Part B (Software Layer):** A two-pass Python Hack assembler (`assembler.py`) with duplicate label warning logic ($K \bmod 3 = 2$).
3. **Part C (Application Layer):** An interactive assembly program (`Box.asm` / `Box.hack`) that dynamically renders a solid black box on screen while any key is pressed, and erases it when released.

---

## 📐 Personal Parameters for $K = 74$

* **Personal Number $K$:** $74$
* **Part B Assembler Feature ($K \bmod 3$):**  
  $$74 \bmod 3 = 2$$  
  *Feature:* Prints a line-numbered warning if the same label (e.g. `(LOOP)`) is declared twice, without crashing.
* **Part C Box Position & Dimensions:**
  * **Starting Row:** Row $K = 74$  
    $$\text{Screen Base Address} = \text{SCREEN} + 32 \times K = 16384 + 32 \times 74 = \mathbf{18752}$$
  * **Height:** Fixed at **20 rows** (Rows 74 to 93)
  * **Width:**  
    $$16 \times ((K \bmod 4) + 1) = 16 \times ((74 \bmod 4) + 1) = 16 \times 3 = \mathbf{48\text{ pixels}}$$  
    Corresponds to **3 consecutive words** per row (`offset 0`, `offset 1`, `offset 2`).

---

## 📁 Repository File Structure

```text
capstone/
├── Memory.hdl                                 # Part A: Memory space (RAM16K, Screen, Keyboard routing)
├── CPU.hdl                                    # Part A: Hack Central Processing Unit
├── Computer.hdl                               # Part A: Top-level Hack Computer chip
├── assembler.py                               # Part B: 2-Pass Hack Assembler in Python
├── Box.asm                                    # Part C: Assembly code to draw interactive box
├── Box.hack                                   # Part C: Assembled 16-bit binary machine code
├── Capstone_Report_Rajiv_Jadon_2501010174.pdf # Final Report for ZOSIMA (with screenshots & code)
└── README.md                                  # Project documentation & execution guide
```

---

## 🚀 How to Run Each Part

### 1. Part A – Hardware Simulation (Official Tests)
1. Open the [Nand to Tetris Web IDE](https://nand2tetris.github.io/web-ide/chip).
2. Select **Project 05** and choose the chip (`Memory`, `CPU`, or `Computer`).
3. Load the corresponding HDL file and test script (`Memory.tst`, `CPU.tst`, etc.).
4. Set speed to **Fast** and click **Run (`>>`)**.
5. Displays: `"End of script - Comparison ended successfully"`.

### 2. Part B – Python Assembler
Open Terminal in this directory and execute:
```bash
# Normal assembly:
python assembler.py Box.asm Box.hack

# Test duplicate label warning (K mod 3 = 2):
python assembler.py test_dup.asm test_dup.hack
```
**Output:**
```text
Assembly successful: Box.asm -> Box.hack (39 instructions)
```

### 3. Part C – Interactive Box Program
1. Open the [Nand to Tetris CPU Emulator](https://nand2tetris.github.io/web-ide/cpu).
2. Click **Load Program** (folder icon) and select `Box.hack`.
3. Set **Animate** to **"No animation"** (Fastest speed).
4. Click **Run (`>>`)**.
5. Click on the screen / keyboard area and **press and hold any key**:
   * A solid black box ($48 \times 20$ pixels) appears at Row 74!
   * Release key &rarr; box clears back to white!

---

## 🛠️ Viva Voce Cheat Sheet (On-the-Spot Code Modifications)

* **Move the Box Down (e.g. by 10 rows):**  
  In `Box.asm`, change line 40: `@18752` &rarr; `@19072` (since $18752 + 32 \times 10 = 19072$).
* **Change Box Height (e.g. to 30 rows):**  
  In `Box.asm`, change line 46: `@20` &rarr; `@30`.
* **Change Box Width (e.g. to 4 words / 64 pixels):**  
  In `ROW_LOOP`, add one more word write:
  ```asm
  A=A+1
  M=D
  ```
Reassemble with `python assembler.py Box.asm Box.hack` and reload in CPU Emulator.

---

## 👨‍💻 Author

* **Student:** Rajiv Jadon
* **Roll No:** 2501010174
* **Faculty Guide:** Prof. Shyam Adamya
* **University:** K.R. Mangalam University
