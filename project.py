"""
Word Frequency Analyzer Project (Tkinter + Python)
--------------------------------------------------
This program allows the user to enter or import text
and analyze the frequency of each word. Results are
displayed in a GUI table and can be visualized in a
bar chart.

"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import re
from collections import Counter
import matplotlib.pyplot as plt


# ==============================================================
#               MAIN APPLICATION CLASS
# ==============================================================
class WordFrequencyAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Frequency Analyzer")
        self.root.geometry("1000x650")

        # Create all GUI components
        self.create_widgets()


    # ==========================================================
    #               CREATE UI ELEMENTS
    # ==========================================================
    def create_widgets(self):

        # -------------------------------
        #   TEXT INPUT LABEL
        # -------------------------------
        label = tk.Label(self.root, text="Enter or Paste Text Below:",
                         font=("Arial", 15))
        label.pack(pady=8)

        # -------------------------------
        #   TEXT BOX FOR INPUT
        # -------------------------------
        self.text_box = tk.Text(self.root, height=12, wrap="word",
                                font=("Arial", 12))
        self.text_box.pack(padx=10, pady=5, fill=tk.BOTH)

        # -------------------------------
        #   BUTTONS (Open, Analyze, Clear)
        # -------------------------------
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Open Text File", width=15,
                command=self.open_file).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Analyze", width=15,
                command=self.analyze).grid(row=0, column=1, padx=10)

        tk.Button(button_frame, text="Clear Text", width=15,
                command=self.clear_text).grid(row=0, column=2, padx=10)

        tk.Button(button_frame, text="Clear Results", width=15,
                command=self.clear_results).grid(row=0, column=3, padx=10)


        # -------------------------------
        #   TABLE LABEL
        # -------------------------------
        table_label = tk.Label(self.root, text="Word Frequency Results:",
                               font=("Arial", 15))
        table_label.pack(pady=8)

        # -------------------------------
        #   TREEVIEW TABLE
        # -------------------------------
        self.tree = ttk.Treeview(
            self.root,
            columns=("Word", "Frequency"),
            show="headings",
            height=12
        )

        # Table headings
        self.tree.heading("Word", text="Word")
        self.tree.heading("Frequency", text="Frequency")

        # Column width
        self.tree.column("Word", width=350)
        self.tree.column("Frequency", width=150)

        # Place the table
        self.tree.pack(padx=10, pady=10, fill=tk.BOTH)


        # -------------------------------
        #   BUTTON FOR BAR CHART
        # -------------------------------
        tk.Button(self.root, text="Show Bar Chart",
                  font=("Arial", 12),
                  command=self.show_chart).pack(pady=15)



    # ==========================================================
    #               FUNCTION: OPEN FILE
    # ==========================================================
    def open_file(self):
        """Open a .txt file and display its content in the text box."""
        file_path = filedialog.askopenfilename(
            title="Open Text File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    text = file.read()
                    self.text_box.delete("1.0", tk.END)
                    self.text_box.insert(tk.END, text)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file:\n{e}")


    # ==========================================================
    #               FUNCTION: ANALYZE TEXT
    # ==========================================================
    def analyze(self):
        """Analyze the text and count word frequencies."""

        # Get text from text box
        text = self.text_box.get("1.0", tk.END).strip()

        if not text:
            messagebox.showwarning("Warning", "Please enter some text to analyze.")
            return

        # Convert text into words (regex removes punctuation)
        words = re.findall(r"\b[a-zA-Z']+\b", text.lower())

        # Count each word
        word_counts = Counter(words)

        # Clear old results in table
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Insert new results
        for word, freq in word_counts.most_common():
            self.tree.insert("", tk.END, values=(word, freq))

        # Save results for chart use
        self.word_counts = word_counts


    # ==========================================================
    #               FUNCTION: SHOW CHART
    # ==========================================================
    def show_chart(self):
        """Display a bar chart of top 10 most frequent words."""
        if not hasattr(self, "word_counts") or not self.word_counts:
            messagebox.showwarning("Warning", "Please analyze text first.")
            return

        # Get top 10 frequent words
        top_words = self.word_counts.most_common(10)
        words = [w for w, _ in top_words]
        freqs = [f for _, f in top_words]

        # Plot bar chart
        plt.figure(figsize=(10, 6))
        plt.bar(words, freqs)
        plt.xlabel("Words")
        plt.ylabel("Frequency")
        plt.title("Top 10 Most Frequent Words")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


    # ==========================================================
    #               FUNCTION: CLEAR TEXT BOX
    # ==========================================================
    def clear_text(self):
        self.text_box.delete("1.0", tk.END)


    # ==========================================================
    #               FUNCTION: CLEAR RESULTS TABLE
    # ==========================================================
    def clear_results(self):
        for row in self.tree.get_children():
            self.tree.delete(row)



# ==============================================================
#               RUN THE APPLICATION
# ==============================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = WordFrequencyAnalyzer(root)
    root.mainloop()
