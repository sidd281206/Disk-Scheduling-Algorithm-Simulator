import tkinter as tk
from tkinter import ttk, messagebox
import algorithms
import visualization
import utils

class DiskSchedulingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Disk Scheduling Algorithm Simulator")
        self.root.geometry("650x650")
        self.root.minsize(500, 500)
        
        # UI Styling
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Data members to hold state
        self.current_sequence = None
        self.current_algo = None
        self.comparison_results = None
        
        self.create_widgets()
        
    def create_widgets(self):
        # 1. Title Label
        title_lbl = ttk.Label(self.root, text="Disk Scheduling Algorithms", font=("Helvetica", 16, "bold"))
        title_lbl.pack(pady=10)
        
        # 2. Input Frame
        input_frame = ttk.LabelFrame(self.root, text="Input Parameters", padding=15)
        input_frame.pack(fill="x", padx=20, pady=5)
        
        # Requests Input
        ttk.Label(input_frame, text="Request Queue (comma-separated):", font=(None, 10)).grid(row=0, column=0, sticky="w", pady=8)
        self.entry_requests = ttk.Entry(input_frame, width=50, font=(None, 11))
        # Default typical textbook example
        self.entry_requests.insert(0, "98, 183, 37, 122, 14, 124, 65, 67")
        self.entry_requests.grid(row=0, column=1, sticky="w", pady=8, padx=10)
        
        # Initial Head Input
        ttk.Label(input_frame, text="Initial Head Position:", font=(None, 10)).grid(row=1, column=0, sticky="w", pady=8)
        self.entry_head = ttk.Entry(input_frame, width=20, font=(None, 11))
        self.entry_head.insert(0, "53")
        self.entry_head.grid(row=1, column=1, sticky="w", pady=8, padx=10)
        
        # Disk Size Input
        ttk.Label(input_frame, text="Disk Size (e.g., 200 for 0-199):", font=(None, 10)).grid(row=2, column=0, sticky="w", pady=8)
        self.entry_size = ttk.Entry(input_frame, width=20, font=(None, 11))
        self.entry_size.insert(0, "200")
        self.entry_size.grid(row=2, column=1, sticky="w", pady=8, padx=10)
        
        # Algorithm Dropdown
        ttk.Label(input_frame, text="Select Algorithm:", font=(None, 10)).grid(row=3, column=0, sticky="w", pady=8)
        self.algo_var = tk.StringVar()
        self.algo_dropdown = ttk.Combobox(input_frame, textvariable=self.algo_var, state="readonly", font=(None, 11), width=18)
        self.algos = ["FCFS", "SSTF", "SCAN", "C-SCAN", "LOOK", "C-LOOK", "Compare All"]
        self.algo_dropdown['values'] = self.algos
        self.algo_dropdown.current(0)
        self.algo_dropdown.grid(row=3, column=1, sticky="w", pady=8, padx=10)
        
        # 3. Action Buttons Frame
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", padx=20, pady=10)
        
        self.btn_execute = ttk.Button(btn_frame, text="Execute Algorithm", command=self.execute)
        self.btn_execute.pack(side="left", padx=5, ipadx=10, ipady=5)
        
        self.btn_graph = ttk.Button(btn_frame, text="Show Graph(s)", command=self.show_graph, state="disabled")
        self.btn_graph.pack(side="left", padx=5, ipadx=10, ipady=5)
        
        self.btn_clear = ttk.Button(btn_frame, text="Clear Output", command=self.clear_output)
        self.btn_clear.pack(side="right", padx=5, ipadx=5, ipady=5)
        
        # 4. Output Display Area
        output_frame = ttk.LabelFrame(self.root, text="Execution Results", padding=10)
        output_frame.pack(fill="both", expand=True, padx=20, pady=5)
        
        # Add Scrollbar to Text Widget
        scroll_y = ttk.Scrollbar(output_frame, orient="vertical")
        self.txt_output = tk.Text(output_frame, height=12, wrap=tk.WORD, yscrollcommand=scroll_y.set, font=("Courier", 11), bg="#f4f4f4")
        scroll_y.config(command=self.txt_output.yview)
        scroll_y.pack(side="right", fill="y")
        self.txt_output.pack(fill="both", expand=True)

    def print_to_output(self, text):
        """Helper to append text to the output area."""
        self.txt_output.insert(tk.END, text + "\n")
        # Scroll to bottom
        self.txt_output.see(tk.END)

    def clear_output(self):
        """Erases the contents of the text widget."""
        self.txt_output.delete("1.0", tk.END)

    def execute(self):
        # 1. Parse and validate inputs
        req_str = self.entry_requests.get()
        head_str = self.entry_head.get()
        size_str = self.entry_size.get()
        
        valid, result = utils.validate_inputs(req_str, head_str, size_str)
        if not valid:
            messagebox.showerror("Input Validation Error", result)
            return

        requests, head, size = result
        algo_name = self.algo_var.get()
        
        # Reset previous states
        self.btn_graph.config(state="disabled")
        self.current_sequence = None
        self.current_algo = None
        self.comparison_results = None
        
        # Map algorithm names to their functions
        algo_mapping = {
            "FCFS": algorithms.fcfs,
            "SSTF": algorithms.sstf,
            "SCAN": algorithms.scan,
            "C-SCAN": algorithms.c_scan,
            "LOOK": algorithms.look,
            "C-LOOK": algorithms.c_look
        }
        
        self.print_to_output("-" * 50)
        
        if algo_name == "Compare All":
            self.print_to_output("Running multiple algorithms for comparison...\n")
            results = {}
            for name, func in algo_mapping.items():
                seq, total_time = func(requests, head, size)
                results[name] = total_time
                avg_time = total_time / len(requests)
                self.print_to_output(f"{name:8s} | Total Seek Time: {total_time} | Avg: {avg_time:.2f}")
                
            # Formatting Best Algorithm
            best_algo = min(results, key=results.get)
            self.print_to_output(f"\n=> Conclusion: Best Algorithm is {best_algo} with time {results[best_algo]} <= ")
            
            self.comparison_results = results
            self.btn_graph.config(state="normal")
            
        else:
            self.print_to_output(f"Executing {algo_name} Algorithm...")
            func = algo_mapping[algo_name]
            
            seq, total_time = func(requests, head, size)
            
            seq_str = " -> ".join(map(str, seq))
            
            self.print_to_output(f"Sequence:   {seq_str}")
            self.print_to_output(f"Seek Time:  {total_time}")
            self.print_to_output(f"Avg Seek:   {total_time / len(requests):.2f}")
            
            self.current_sequence = seq
            self.current_algo = algo_name
            self.btn_graph.config(state="normal")
            
    def show_graph(self):
        try:
            if self.algo_var.get() == "Compare All" and self.comparison_results:
                visualization.plot_comparison(self.comparison_results, show=True)
            elif self.current_sequence:
                visualization.plot_seek_sequence(self.current_sequence, self.current_algo, show=True)
        except Exception as e:
            messagebox.showerror("Graphing Error", f"An error occurred while generating the graph:\n{e}")

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = DiskSchedulingApp(root)
        root.mainloop()
    except Exception as e:
        print(f"Error starting application: {e}")
