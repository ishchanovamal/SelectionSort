---
title: SelectionSort
sdk: gradio
emoji: 📊
colorFrom: blue
colorTo: green
app_file: selection_sort_gradio.py
pinned: false
---

## Selection Sort Visualizer (Gradio)


## Pillars of Computational Thinking

Decomposition:
	The functional algorithm will be broken down into several smaller steps:
	- A list of integers will be randomly generated, or user generated
	- Initialize GUI. Will be a set of bars of different sizes to represent the different values in the list.
	- Create an outer Loop (i from 0 → n−1). Index [i] will be the minimum. 
	- Create an inner Loop (j from i+1 → n−1). Compare each element to the current minimum (which is updated if a smaller value is found).
	- Swap the smallest value into position [i].
	- Update visuals by redrawing bars after each comparison
	- Show sorted list upon completion

Pattern Recognition:
	Selection sort exhibits repeating patterns:
	- Comparing adjacent values: Repeated scanning of the unsorted section.
	- Finding the smallest remaining value: Repeatedly selecting the next minimum.
	- Swapping values: Always swapping one smallest value with its correct position.
	- Decreasing search space: Each iteration shortens the unsorted list.

Abstraction:
	We will only keep the parts that help the user understand the algorithm visually:
	- Vertical bars of different sizes representing each value
	- The real time swapping of each value by the algorithm
	We hide of all the unnecessary details:
	- Internal variables like i and j
	- Various micro-operations like pointer changes

Algorithm Design:
	Input: 
	- The user will input a list of integers.
	- The user will press the generate list button
	- The user will press the start sorting button
	Processing:
	- Buttons will be disabled during sorting
	- For each iteration: Highlight current index [i], scan through [j] values, update minimum element when changed.
	- Preform swap
	- Redraw all the bars
	Output: 
	- Animated sorting of the list with selection sort
	- Fully sorted list
	- Visual confirmation upon completion
	
	GUI Components:
	- Canvas for displaying vertical bars
	- Buttons to generate, sort, and reset
	- Various labels for instructions and sorting status

	Data Types:
	- List of integers
	- Internal comparisons using integers
	- Visual elements using rectangles


## Hugging Face Link

https://huggingface.co/spaces/AmalIshchanov/SelectionSortDemonstration


## Author and Acknowledgement

Amal Ishchanov
12/04/2025