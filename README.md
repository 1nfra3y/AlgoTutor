# AlgoTutor — Interactive Algorithm Visualiser

**AlgoTutor** is a Python-based educational application that helps beginners understand algorithms through interactive, step-by-step visualisations. Rather than displaying only a final result, the application pairs each visual step with an explanation of what is happening and why.

Built with **Python and Streamlit**, AlgoTutor presents 17 algorithms across five categories.

## Features

* **Guided lessons:** Introductions, core concepts, execution steps, final results and complexity summaries.
* **Visual explanations:** Bar charts for arrays and graphical demonstrations for graph-based algorithms, with highlighted operations.
* **Playback controls:** Previous, Next, Play, Pause and Reset; manual stepping is the default.
* **Adjustable speed:** Automatic playback can be set from 1 to 8 seconds per step (4 seconds by default).
* **View the code:** Switch between guided pseudocode and the actual Python function used by the application.
* **Input options:** Use a sample array or provide custom values for sorting and searching. Select start and destination nodes for pathfinding, and enter values for mathematical algorithms.
* **Algorithm notes:** Read a short explanation and time/space-complexity information for each algorithm.

## Algorithms included

|Category|Algorithms|
|-|-|
|Sorting (6)|Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort, Heap Sort|
|Searching (3)|Linear Search, Binary Search, Jump Search|
|Pathfinding (4)|Breadth-First Search (BFS), Depth-First Search (DFS), Dijkstra's Algorithm, A\* Search|
|Graph algorithms (2)|Prim's Minimum Spanning Tree, Kruskal's Minimum Spanning Tree|
|Mathematical (2)|Euclidean Algorithm (GCD), Sieve of Eratosthenes|

## Getting started

### Prerequisites

* Python 3.9 or newer (a recent Python version is recommended)
* `pip`

### Installation

1. Download or clone this repository.
2. Open a terminal in the repository folder.
3. Install the required packages:

```bash
   python -m pip install streamlit matplotlib
   ```

On Windows, you can use `py -m pip install streamlit matplotlib` instead.

4. Start the application:

```bash
   python -m streamlit run app.py
   ```

On Windows, you can use `py -m streamlit run app.py` instead.

5. Open the local address shown in the terminal (usually **http://localhost:8501**).

## How to use AlgoTutor

1. Select an algorithm category from the sidebar.
2. Select an algorithm to open its lesson.
3. Choose the available sample or custom inputs.
4. Read the teacher's introduction and follow the visualisation.
5. Use **Next** and **Previous** to study operations individually, or **Play** to advance automatically.
6. Open **Guided pseudocode** or **Actual Python code** to connect each step with the implementation.
7. Review the output and complexity explanation at the end of the lesson.

> \*\*Note:\*\* Binary Search and Jump Search use sorted data. Their returned indices refer to the sorted array, not the original input order. DFS does not necessarily return a shortest path. Dijkstra's Algorithm requires non-negative edge weights; A\* also depends on a suitable heuristic.

## Project structure

```text
Algorithm visualiser/
├── app.py                 # Streamlit interface and guided visualisations
├── sorting.py             # Sorting algorithm implementations
├── searching.py           # Searching algorithm implementations
├── pathfinding.py         # BFS, DFS, Dijkstra and A\*
├── graph\_algorithms.py    # Prim's and Kruskal's algorithms
├── mathematical.py        # Euclidean GCD and Sieve of Eratosthenes
├── test\_algorithms.py     # Basic algorithm tests
└── README.md              # Project documentation
```

## Testing

The underlying algorithm implementations have been checked using a Python test script. Run:

```bash
python test\_algorithms.py
```

Or, on Windows:

```bash
py test\_algorithms.py
```

The interactive interface should also be tested manually to ensure that visual highlights, explanations, controls and final outputs agree.

## Screenshots

### Sorting Algorithms

!\[Bubble Sort](screenshots/sorting.png)

### Searching Algorithms

!\[Linear Search](screenshots/searching.png)

### Pathfinding Algorithms

!\[Dijkstra's Algorithm](screenshots/pathfinding.png)

### Graph Algorithms

!\[Prim's Minimum Spanning Tree](screenshots/graph\_algorithms.png)

### Mathematical Algorithms

!\[Euclidean GCD](screenshots/mathematical.png)

## Limitations and possible future improvements

* The graph lessons use predefined sample graphs rather than a graph editor.
* The virtual teacher uses prepared explanations linked to algorithm steps; it is not an AI chatbot.
* Further testing and UI refinements can improve accessibility and the clarity of individual algorithm traces.
* Potential future extensions include editable graphs, more algorithms and synchronised highlighting of the actual Python source lines.

## Purpose

This project was developed as an independent Computer Science learning project to explore the implementation, visualisation and explanation of common algorithms. Its aim is to make the reasoning behind algorithms easier to follow for learners who are new to programming.

## References and Acknowledgements

AlgoTutor uses Python and Streamlit to create interactive demonstrations of standard computer science algorithms, including sorting, searching, pathfinding, minimum spanning trees and mathematical algorithms.

The application does not require external datasets. Its sample arrays, graphs and numerical inputs are defined within the application, and supported lessons also accept custom user inputs.

Any third-party code or teaching resources directly adapted for the project should be credited here, including their relevant licences where applicable.

