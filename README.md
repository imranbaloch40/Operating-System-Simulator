


# 🖥️ Operating System Simulator

### A Modern Interactive Desktop Application for Learning Operating System Concepts

A Python-based Operating System Simulator designed to help students understand, explore, and visualize fundamental Operating System concepts through practical, interactive simulations.

The application brings together three important areas of Operating Systems: **CPU Scheduling, Contiguous Memory Allocation, and Page Replacement** in one desktop application with a modern graphical user interface.

---

## 📌 About the Project

Operating Systems are an essential part of Computer Science. Concepts such as process scheduling, memory allocation, and virtual memory are often difficult for students to understand through theoretical explanations alone.

The **Operating System Simulator** was developed to make these concepts easier to learn by providing an interactive environment where users can enter their own inputs, execute different algorithms, and observe simulation results visually.

Instead of studying algorithms only through textbooks, users can experiment with different scenarios and understand how operating system mechanisms work in practice.

The application is developed in Python using Tkinter and includes a redesigned graphical interface with a premium dark theme, visual representations, organized results, and interactive controls.

## 🎯 Why Was This Project Developed?

The main motivation behind this project is to bridge the gap between theoretical Operating System knowledge and practical understanding.

Students commonly face difficulties when learning how a CPU selects processes, how memory blocks are allocated, and how page replacement algorithms manage limited memory frames.

This simulator addresses these learning challenges by providing:

- Practical demonstrations of important OS algorithms.
- Interactive inputs for experimenting with different scenarios.
- Visual representations of scheduling and memory operations.
- Performance metrics to understand algorithm behavior.
- An organized graphical interface for easier navigation.
- An educational environment for university students and beginners.

## 🎯 Project Objectives

The primary objectives of this project are:

1. To demonstrate fundamental Operating System algorithms through simulations.
2. To provide an interactive environment for understanding CPU scheduling.
3. To visualize contiguous memory allocation techniques.
4. To demonstrate virtual memory and page replacement mechanisms.
5. To calculate and present important simulation performance metrics.
6. To make complex theoretical concepts easier to understand.
7. To provide a modern and user-friendly desktop interface.

---

# ✨ Main Features

The application consists of three major simulation modules.

## 1. CPU Scheduling Module

The CPU Scheduling module demonstrates how an Operating System manages processes and allocates CPU execution time.

Users can enter process information, select a scheduling algorithm, run simulations, and analyze the results through tables and Gantt chart visualizations.

### Supported Algorithms

**First Come First Serve (FCFS)**

Processes are executed according to their arrival order. The process that arrives first receives CPU execution first.

**Shortest Job First (SJF - Non-Preemptive)**

The process with the shortest burst time among the available processes is selected for execution. Once execution begins, it continues until completion.

**Shortest Remaining Time First (SRTF)**

A preemptive scheduling approach in which the process with the shortest remaining execution time is selected.

**Round Robin (RR)**

Each process receives CPU time according to a predefined time quantum. Processes that are not completed return to the ready queue.

### CPU Scheduling Features

- Process input and management.
- Process arrival times.
- Process burst times.
- Scheduling algorithm selection.
- Round Robin time quantum.
- Completion time calculation.
- Turnaround time calculation.
- Waiting time calculation.
- Average scheduling metrics.
- Gantt chart visualization.

### Important Scheduling Metrics

- **Completion Time (CT):** The time at which a process finishes execution.
- **Turnaround Time (TAT):** Total time taken by a process from arrival to completion.
- **Waiting Time (WT):** Total time a process spends waiting in the ready queue.

Common formulas:

TAT = Completion Time - Arrival Time

WT = Turnaround Time - Burst Time

---

## 2. Memory Allocation Module

The Memory Allocation module demonstrates how an Operating System assigns available memory blocks to processes.

Users can provide memory block sizes and process memory requirements, select an allocation strategy, and observe how memory is assigned.

### Supported Algorithms

**First Fit**

Allocates a process to the first available memory block that is large enough to accommodate it.

**Best Fit**

Selects the smallest available memory block that can accommodate the process.

**Worst Fit**

Selects the largest available memory block for process allocation.

### Memory Allocation Features

- Input of available memory blocks.
- Input of process memory requirements.
- First Fit allocation.
- Best Fit allocation.
- Worst Fit allocation.
- Memory block allocation results.
- Process allocation status.
- Internal fragmentation information.
- Visual memory block representation.

### Learning Outcomes

This module helps users understand:

- How operating systems allocate memory.
- How different allocation strategies behave.
- How process size affects memory allocation.
- Why memory fragmentation occurs.
- How allocation strategies can produce different results.

---

## 3. Page Replacement Module

The Page Replacement module demonstrates how virtual memory manages page requests when the available memory frames are limited.

Users can provide a page reference string and frame size, execute page replacement algorithms, and compare their results.

### Supported Algorithms

**First In First Out (FIFO)**

Replaces the page that entered memory first.

**Least Recently Used (LRU)**

Replaces the page that has not been accessed for the longest period of time.

**Optimal Page Replacement**

Replaces the page whose next use is farthest in the future.

### Page Replacement Features

- Page reference string input.
- Frame size configuration.
- FIFO page replacement.
- LRU page replacement.
- Optimal page replacement.
- Page frame visualization.
- Page hit calculation.
- Page fault calculation.
- Hit ratio.
- Miss ratio.
- Algorithm result comparison.

### Important Concepts

- **Page Hit:** Occurs when a requested page is already available in memory.
- **Page Fault:** Occurs when a requested page is not available in the current memory frames.
- **Hit Ratio:** Percentage of page requests that are successfully found in memory.
- **Miss Ratio:** Percentage of page requests that result in page faults.

This module helps students understand how different page replacement strategies affect memory performance.

---

# 🎨 Modern User Interface

The application originally had a simple graphical interface. It was redesigned to provide a more polished and professional desktop experience.

### Interface Improvements

- Premium dark navy background.
- Blue and purple accent colors.
- Modern dashboard layout.
- Professional sidebar navigation.
- Improved buttons and input controls.
- Rounded interface elements.
- Better spacing and typography.
- Organized result tables.
- Improved CPU scheduling Gantt chart presentation.
- Visual memory block maps.
- Page frame summaries.
- Appearance toggle.

The redesign focuses on improving the visual experience and usability while preserving the existing simulation algorithms and calculations.

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| Tkinter | Desktop graphical user interface |
| Matplotlib | Gantt chart visualization |
| ttk.Treeview | Tabular results and data presentation |
| Git | Version control |
| GitHub | Project hosting and documentation |

---

# 📂 Project Structure

```text
Operating-System-Simulator/
│
├── main.py
│
├── cpu_scheduling.py
│
├── memory_allocation.py
│
├── page_replacement.py
│
├── main.spec
│
├── README.md
│
├── .gitignore
│
└── demo/
    └── OS-Simulator-Demo.mp4
```

### Python File Description

| File | Description |
|---|---|
| main.py | Main application and GUI entry point |
| cpu_scheduling.py | CPU Scheduling module |
| memory_allocation.py | Memory Allocation module |
| page_replacement.py | Page Replacement module |
| main.spec | PyInstaller build configuration |
| README.md | Project documentation |
| demo/ | Application demonstration video |

---

# 💻 Installation and Setup Guide

Follow these instructions to download and run the Operating System Simulator on a Windows computer.

## Requirements

Before starting, make sure you have:

- Windows 10 or Windows 11.
- Python 3.8 or newer.
- Visual Studio Code.
- Matplotlib.
- Git (required only when using the Git clone method).

Tkinter is normally included with standard Windows Python installations.

---

## Method 1: Download the Project as ZIP

This method is suitable for users who do not have Git installed.

### Step 1: Download the Repository

Visit the project repository:

https://github.com/imranbaloch40/Operating-System-Simulator

1. Open the repository page.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Locate the extracted project folder containing `main.py`.

### Step 2: Open the Project in VS Code

1. Open Visual Studio Code.
2. Select **File → Open Folder**.
3. Choose the extracted `Operating-System-Simulator` folder.
4. Confirm that `main.py` is visible in the Explorer panel.

### Step 3: Open the VS Code Terminal

Inside Visual Studio Code:

1. Select **Terminal** from the top menu.
2. Click **New Terminal**.
3. Make sure the terminal is opened inside the project directory.

### Step 4: Verify Python Installation

Run this command in the VS Code PowerShell terminal:

```powershell
py --version
```

If Python is correctly installed, its version will be displayed.

### Step 5: Install Required Dependency

Run:

```powershell
py -m pip install matplotlib
```

This installs Matplotlib, which is used for graphical visualization.

### Step 6: Run the Application

Execute:

```powershell
py main.py
```

The Operating System Simulator graphical application should now launch.

---

## Method 2: Clone the Repository Using Git

Users who have Git installed can download the project directly through the terminal.

### Step 1: Open VS Code Terminal

Open the terminal in the directory where you want to download the project.

### Step 2: Clone the Repository

```powershell
git clone https://github.com/imranbaloch40/Operating-System-Simulator.git
```

### Step 3: Enter the Project Directory

```powershell
cd Operating-System-Simulator
```

### Step 4: Install Matplotlib

```powershell
py -m pip install matplotlib
```

### Step 5: Run the Application

```powershell
py main.py
```

The simulator will launch in a separate desktop window.

---

# 📖 How to Use the Application

## CPU Scheduling

1. Open the CPU Scheduling module from the dashboard.
2. Enter the number of processes.
3. Generate the process input fields.
4. Enter the arrival and burst times.
5. Select an available scheduling algorithm.
6. Provide a time quantum when using Round Robin.
7. Execute the simulation.
8. Review the scheduling table and Gantt chart.

## Memory Allocation

1. Open the Memory Allocation module.
2. Enter available memory block sizes as comma-separated integers.
3. Enter process memory requirements as comma-separated integers.
4. Choose First Fit, Best Fit, or Worst Fit.
5. Execute the simulation.
6. Review process allocation and memory visualization.

Example input:

Memory Blocks:
```text
100, 500, 200, 300, 600
```

Process Requests:
```text
212, 417, 112, 426
```

## Page Replacement

1. Open the Page Replacement module.
2. Enter the number of available memory frames.
3. Enter the page reference string using comma-separated values.
4. Execute the simulation.
5. Review the page frames and calculated results.
6. Compare the page replacement algorithms.

Example:

Frame Size:
```text
3
```

Reference String:
```text
7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2
```

---

# 🎥 Application Demonstration

A demonstration video of the Operating System Simulator is included in this repository.

**Watch the application demonstration:**

[▶ View Operating System Simulator Demo](demo/OS-Simulator-Demo.mp4)

The video demonstrates the application's graphical interface and its major simulation modules.

---

# 🔧 Troubleshooting

### Python command is not recognized

Try:

```powershell
python --version
```

If Python is installed and the command works, use:

```powershell
python -m pip install matplotlib
python main.py
```

### Matplotlib Module Not Found

Run:

```powershell
py -m pip install matplotlib
```

### Main.py File Not Found

Make sure the VS Code terminal is inside the correct project directory.

Verify the files:

```powershell
dir
```

You should see `main.py` along with the other project files.

### Tkinter Error

Check whether Tkinter is available:

```powershell
py -m tkinter
```

A small Tkinter demonstration window should appear if it is installed correctly.

---

# 🚀 Future Enhancements

Potential future improvements include:

- Additional CPU scheduling algorithms.
- More memory management techniques.
- Additional page replacement strategies.
- Enhanced simulation animations.
- More detailed performance comparisons.
- Additional interactive educational features.
- Further graphical interface improvements.

---

# 🎓 Project Purpose and Educational Value

The Operating System Simulator is an educational project intended to support practical learning of fundamental Operating System concepts.

It provides students with an opportunity to experiment with algorithms, understand their execution behavior, and observe how operating systems manage processes and memory.

By combining theoretical concepts with interactive simulations, the project makes learning more practical, engaging, and accessible.

---

# 👨‍💻 Author

**Imran Ali**

GitHub Profile:

https://github.com/imranbaloch40

### Project Repository

https://github.com/imranbaloch40/Operating-System-Simulator

---

**Operating System Simulator — Learn, Simulate, and Understand Operating System Concepts.**
