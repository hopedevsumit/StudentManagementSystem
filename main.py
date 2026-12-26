import tkinter as tk

from gui import StudentManagementGUI


def main():

    root = tk.Tk()

    StudentManagementGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()