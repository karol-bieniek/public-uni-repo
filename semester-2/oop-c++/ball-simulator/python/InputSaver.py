import tkinter as tk
import os


class InputSaver:
    def __init__(self, save_path="data/init.txt"):
        self.save_path = save_path

        self.root = tk.Tk()
        self.root.title("Input Saver")

        self.label1 = tk.Label(self.root, text="How many objects should start moving:")
        self.entry1 = tk.Entry(self.root)

        self.label2 = tk.Label(self.root, text="How many objects should start still:")
        self.entry2 = tk.Entry(self.root)
        self.label3 = tk.Label(self.root, text="For how long should the objects remain infected (s):")
        self.entry3 = tk.Entry(self.root)

        self.start_button = tk.Button(self.root, text="Start", command=self.save_and_close)

        self.label1.pack(pady=(10, 0))
        self.entry1.pack(pady=5)
        self.label2.pack(pady=(10, 0))
        self.entry2.pack(pady=5)
        self.label3.pack(pady=(10, 0))
        self.entry3.pack(pady=5)
        self.start_button.pack(pady=15)

    def save_and_close(self):
        value1 = self.entry1.get()
        value2 = self.entry2.get()
        value3 = self.entry3.get()

        os.makedirs(os.path.dirname(self.save_path), exist_ok=True)

        with open(self.save_path, "w") as f:
            f.write(f"{value1}\n")
            if value2 == "":
                f.write(f"{0}\n")
            else:
                f.write(f"{value2}\n")
            f.write(f"{value3}\n")

        self.root.destroy()

    def run(self):
        self.root.mainloop()
