import matplotlib.pyplot as plt
import matplotlib.cm as cm

def plot_seek_sequence(sequence, algorithm_name, show=True):
    """Plots the path of the disk head movement as a line graph."""
    plt.figure(figsize=(10, 6))
    
    # x axis: Tracks, y axis: sequence steps
    y = list(range(len(sequence)))
    
    plt.plot(sequence, y, color='royalblue', marker='o', linestyle='-', linewidth=2, markersize=8)
    
    plt.title(f"Disk Head Movement - {algorithm_name}", fontsize=14, pad=15)
    plt.xlabel("Track / Cylinder Number", fontsize=12)
    plt.ylabel("Request Processing Order", fontsize=12)
    
    # Invert the y-axis so time goes down
    plt.gca().invert_yaxis()
    
    # Annotate the points with track numbers to make the exact sequence clear
    for i, track in enumerate(sequence):
        offset = (5, 5) if i % 2 == 0 else (5, -15) # stagger text slightly so they don't overlap as easily
        plt.annotate(str(track), (sequence[i], y[i]), textcoords="offset points", xytext=offset, ha='center', fontsize=9, fontweight='bold')
        
    # Better grid
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if show:
        plt.show()

def plot_comparison(results_dict, show=True):
    """Plots a bar chart comparing the total seek times of multiple algorithms."""
    plt.figure(figsize=(12, 7))
    
    algorithms = list(results_dict.keys())
    seek_times = list(results_dict.values())
    
    # Identify best algorithm (minimum seek time)
    min_seek = min(seek_times)
    
    # Apply a dynamic color palette: 'green' for the winner, 'skyblue' for others
    colors = ['#2ca02c' if st == min_seek else '#1f77b4' for st in seek_times]
    
    # Plot bars
    bars = plt.bar(algorithms, seek_times, color=colors, width=0.6, edgecolor='black', linewidth=1.2)
    
    plt.title("Comparison of Total Seek Times", fontsize=16, fontweight='bold', pad=15)
    plt.xlabel("Disk Scheduling Algorithms", fontsize=13)
    plt.ylabel("Total Seek Time (Tracks)", fontsize=13)
    
    # Put values on top of bars
    for bar in bars:
        yval = bar.get_height()
        # adding slight padding above bar so text fits well
        plt.text(bar.get_x() + bar.get_width()/2, yval + (max(seek_times) * 0.02), 
                 int(yval), ha='center', va='bottom', fontsize=11, fontweight='bold')
                 
    # Optional styling tweaks
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Custom Legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#2ca02c', edgecolor='black', label="Best Algorithm (Min Seek)"),
        Patch(facecolor='#1f77b4', edgecolor='black', label="Other Algorithms")
    ]
    plt.legend(handles=legend_elements, loc='upper right', fontsize=11)

    plt.tight_layout()
    
    if show:
        plt.show()
