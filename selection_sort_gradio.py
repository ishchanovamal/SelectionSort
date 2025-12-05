"""
Selection Sort Visualizer using Gradio
"""

import gradio as gr
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO
from PIL import Image

# ---------------------------
# Selection Sort (Step-by-step)
# ---------------------------
def selection_sort_steps(arr):
    arr = arr.copy()
    steps = []
    
    for i in range(len(arr)):
        min_idx = i
        
        # Find smallest element in remaining array
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        # Swap smallest into position i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        
        # Save a snapshot of this step
        steps.append(arr.copy())
    
    return steps

# ---------------------------
# Convert matplotlib plot → image (PIL format)
# ---------------------------
def plot_list(values):
    plt.figure(figsize=(6, 3))
    plt.bar(range(len(values)), values)
    plt.title("Selection Sort Step")
    plt.xlabel("Index")
    plt.ylabel("Value")

    # Save to in-memory file
    buf = BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)

    # Return as PIL Image for Gradio
    return Image.open(buf)

# ---------------------------
# Button callback function
# ---------------------------
def run_selection_sort(array_str):
    try:
        arr = [int(x) for x in array_str.split()]
    except:
        return "Error: Enter numbers separated by spaces.", []
    
    steps = selection_sort_steps(arr)
    images = []
    
    for step in steps:
        img = plot_list(step)
        images.append(img)
    
    return "Sorting complete!", images

# ---------------------------
# Gradio GUI
# ---------------------------
with gr.Blocks() as demo:
    gr.Markdown("# 🔵 Selection Sort Visualizer")
    gr.Markdown("Enter numbers separated by spaces to visualize the selection sort algorithm.")
    
    input_box = gr.Textbox(label="Enter numbers (e.g., 5 3 8 1 4)")
    output_text = gr.Textbox(label="Status")
    output_gallery = gr.Gallery(label="Steps", show_label=True)
    
    run_button = gr.Button("Run Selection Sort")
    run_button.click(run_selection_sort, inputs=input_box, outputs=[output_text, output_gallery])

demo.launch()
