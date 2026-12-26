import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from database import connect_database


class StudentManagementGUI:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Student Management System"
        )

        self.root.geometry(
            "1200x700"
        )

        self.root.minsize(
            1000,
            650
        )

        self.setup_style()

        self.create_layout()

        self.show_dashboard()

    # =====================================================
    # STYLE
    # =====================================================

    def setup_style(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except:
            pass

        style.configure(
            "Treeview",
            rowheight=30,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10)
        )

    # =====================================================
    # MAIN LAYOUT
    # =====================================================

    def create_layout(self):

        # Header
        self.header = tk.Frame(
            self.root,
            height=70,
            bg="#1f2937"
        )

        self.header.pack(
            side="top",
            fill="x"
        )

        tk.Label(
            self.header,
            text="Student Management System",
            font=("Arial", 22, "bold"),
            bg="#1f2937",
            fg="white"
        ).pack(
            side="left",
            padx=25,
            pady=18
        )

        tk.Label(
            self.header,
            text="Python + MySQL",
            font=("Arial", 11),
            bg="#1f2937",
            fg="white"
        ).pack(
            side="right",
            padx=25
        )

        # Sidebar
        self.sidebar = tk.Frame(
            self.root,
            width=210,
            bg="#111827"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        # Main content
        self.content = tk.Frame(
            self.root,
            bg="#f3f4f6"
        )

        self.content.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.create_sidebar()

    # =====================================================
    # SIDEBAR
    # =====================================================

    def create_sidebar(self):

        menu_title = tk.Label(
            self.sidebar,
            text="MAIN MENU",
            font=("Arial", 10, "bold"),
            bg="#111827",
            fg="#9ca3af"
        )

        menu_title.pack(
            pady=(25, 15)
        )

        buttons = [
            ("Dashboard", self.show_dashboard),
            ("Students", self.show_students),
            ("Courses", self.show_courses),
            ("Subjects", self.show_subjects),
            ("Attendance", self.show_attendance),
            ("Marks", self.show_marks),
            ("Reports", self.show_reports)
        ]

        for text, command in buttons:

            button = tk.Button(
                self.sidebar,
                text=text,
                font=("Arial", 11),
                bg="#1f2937",
                fg="white",
                activebackground="#374151",
                activeforeground="white",
                relief="flat",
                width=20,
                height=2,
                command=command,
                cursor="hand2"
            )

            button.pack(
                pady=4,
                padx=10
            )

    # =====================================================
    # CLEAR CONTENT
    # =====================================================

    def clear_content(self):

        for widget in self.content.winfo_children():

            widget.destroy()

    # =====================================================
    # DATABASE HELPER
    # =====================================================

    def execute_query(
        self,
        query,
        values=(),
        fetch=False
    ):

        connection = connect_database()

        if connection is None:

            messagebox.showerror(
                "Database Error",
                "Could not connect to database."
            )

            return None

        cursor = None

        try:

            cursor = connection.cursor()

            cursor.execute(
                query,
                values
            )

            if fetch:

                return cursor.fetchall()

            connection.commit()

            return True

        except Exception as e:

            connection.rollback()

            messagebox.showerror(
                "Database Error",
                str(e)
            )

            return None

        finally:

            if cursor:
                cursor.close()

            connection.close()

    # =====================================================
    # DASHBOARD
    # =====================================================

    def show_dashboard(self):

        self.clear_content()

        # Header
        top_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        top_frame.pack(
            fill="x",
            padx=25,
            pady=20
        )

        tk.Label(
            top_frame,
            text="Dashboard",
            font=("Arial", 24, "bold"),
            bg="#f3f4f6"
        ).pack(
            side="left"
        )

        tk.Button(
            top_frame,
            text="⟳ Refresh",
            font=("Arial", 10, "bold"),
            command=self.show_dashboard,
            cursor="hand2"
        ).pack(
            side="right"
        )

        # =================================================
        # STAT CARDS
        # =================================================

        cards_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        cards_frame.pack(
            fill="x",
            padx=25
        )

        total_students = self.get_count(
            "students"
        )

        total_courses = self.get_count(
            "courses"
        )

        total_subjects = self.get_count(
            "subjects"
        )

        total_marks = self.get_count(
            "marks"
        )

        self.create_stat_card(
            cards_frame,
            "Total Students",
            total_students,
            0
        )

        self.create_stat_card(
            cards_frame,
            "Total Courses",
            total_courses,
            1
        )

        self.create_stat_card(
            cards_frame,
            "Total Subjects",
            total_subjects,
            2
        )

        self.create_stat_card(
            cards_frame,
            "Marks Records",
            total_marks,
            3
        )

        # =================================================
        # ANALYTICS CARDS
        # =================================================

        analytics_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        analytics_frame.pack(
            fill="x",
            padx=25,
            pady=20
        )

        average_marks = self.get_average_marks()

        average_attendance = self.get_average_attendance()

        low_attendance = self.get_low_attendance_count()

        top_student = self.get_top_student()

        self.create_analytics_card(
            analytics_frame,
            "Average Marks",
            f"{average_marks:.2f}%",
            0
        )

        self.create_analytics_card(
            analytics_frame,
            "Average Attendance",
            f"{average_attendance:.2f}%",
            1
        )

        self.create_analytics_card(
            analytics_frame,
            "Low Attendance",
            str(low_attendance),
            2
        )

        top_name = (
            top_student[0]
            if top_student
            else "No Data"
        )

        self.create_analytics_card(
            analytics_frame,
            "Top Student",
            top_name,
            3
        )

        # =================================================
        # LOWER SECTION
        # =================================================

        lower_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        lower_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        # Course distribution
        course_frame = tk.LabelFrame(
            lower_frame,
            text="Students by Course",
            font=("Arial", 11, "bold"),
            bg="white"
        )

        course_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        course_tree = ttk.Treeview(
            course_frame,
            columns=(
                "Course",
                "Students"
            ),
            show="headings"
        )

        course_tree.heading(
            "Course",
            text="Course"
        )

        course_tree.heading(
            "Students",
            text="Students"
        )

        course_tree.column(
            "Course",
            width=280
        )

        course_tree.column(
            "Students",
            width=100,
            anchor="center"
        )

        course_tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        course_rows = self.get_students_by_course()

        for row in course_rows:

            course_tree.insert(
                "",
                "end",
                values=row
            )

        # Top students
        top_frame = tk.LabelFrame(
            lower_frame,
            text="Top Performing Students",
            font=("Arial", 11, "bold"),
            bg="white"
        )

        top_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        top_tree = ttk.Treeview(
            top_frame,
            columns=(
                "Student",
                "Percentage"
            ),
            show="headings"
        )

        top_tree.heading(
            "Student",
            text="Student"
        )

        top_tree.heading(
            "Percentage",
            text="Average %"
        )

        top_tree.column(
            "Student",
            width=250
        )

        top_tree.column(
            "Percentage",
            width=100,
            anchor="center"
        )

        top_tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        top_rows = self.get_top_students()

        for row in top_rows:

            top_tree.insert(
                "",
                "end",
                values=row
            )

    # =====================================================
    # STAT CARD
    # =====================================================

    def create_stat_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = tk.Frame(
            parent,
            bg="white",
            height=120,
            relief="solid",
            borderwidth=1
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=7
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#6b7280"
        ).pack(
            pady=(20, 5)
        )

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            bg="white"
        ).pack()

    # =====================================================
    # ANALYTICS CARD
    # =====================================================

    def create_analytics_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = tk.Frame(
            parent,
            bg="white",
            height=100,
            relief="solid",
            borderwidth=1
        )

        card.grid(
            row=0,
            column=column,
            sticky="nsew",
            padx=7
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="white",
            fg="#6b7280"
        ).pack(
            pady=(15, 5)
        )

        tk.Label(
            card,
            text=value,
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack()

    # =====================================================
    # DATABASE ANALYTICS
    # =====================================================

    def get_count(self, table):

        allowed_tables = [
            "students",
            "courses",
            "subjects",
            "attendance",
            "marks"
        ]

        if table not in allowed_tables:

            return 0

        result = self.execute_query(
            f"SELECT COUNT(*) FROM {table}",
            fetch=True
        )

        if result:

            return result[0][0]

        return 0

    def get_average_marks(self):

        query = """
        SELECT
            AVG(
                (marks_obtained / total_marks) * 100
            )

        FROM marks
        """

        result = self.execute_query(
            query,
            fetch=True
        )

        if result and result[0][0] is not None:

            return float(result[0][0])

        return 0

    def get_average_attendance(self):

        query = """
        SELECT
            AVG(
                (attended_classes / total_classes) * 100
            )

        FROM attendance
        """

        result = self.execute_query(
            query,
            fetch=True
        )

        if result and result[0][0] is not None:

            return float(result[0][0])

        return 0

    def get_low_attendance_count(self):

        query = """
        SELECT COUNT(*)

        FROM attendance

        WHERE
            (attended_classes / total_classes) * 100 < 75
        """

        result = self.execute_query(
            query,
            fetch=True
        )

        if result:

            return result[0][0]

        return 0

    def get_top_student(self):

        query = """
        SELECT
            s.name,

            ROUND(
                AVG(
                    (m.marks_obtained / m.total_marks) * 100
                ),
                2
            ) AS percentage

        FROM marks m

        JOIN students s
            ON m.student_id = s.student_id

        GROUP BY
            s.student_id,
            s.name

        ORDER BY
            percentage DESC

        LIMIT 1
        """

        result = self.execute_query(
            query,
            fetch=True
        )

        if result:

            return result[0]

        return None

    def get_top_students(self):

        query = """
        SELECT
            s.name,

            ROUND(
                AVG(
                    (m.marks_obtained / m.total_marks) * 100
                ),
                2
            ) AS percentage

        FROM marks m

        JOIN students s
            ON m.student_id = s.student_id

        GROUP BY
            s.student_id,
            s.name

        ORDER BY
            percentage DESC

        LIMIT 5
        """

        return self.execute_query(
            query,
            fetch=True
        ) or []

    def get_students_by_course(self):

        query = """
        SELECT
            c.course_name,
            COUNT(s.student_id)

        FROM courses c

        LEFT JOIN students s
            ON c.course_id = s.course_id

        GROUP BY
            c.course_id,
            c.course_name

        ORDER BY
            COUNT(s.student_id) DESC
        """

        return self.execute_query(
            query,
            fetch=True
        ) or []

    # =====================================================
    # STUDENTS
    # =====================================================

    def show_students(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Student Management",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=10
        )

        button_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        button_frame.pack(
            pady=10
        )

        tk.Button(
            button_frame,
            text="Add Student",
            width=15,
            command=self.add_student_window
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        tk.Button(
            button_frame,
            text="Refresh",
            width=15,
            command=self.show_students
        ).grid(
            row=0,
            column=1,
            padx=5
        )

        search_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        search_frame.pack(
            pady=10
        )

        tk.Label(
            search_frame,
            text="Search:",
            bg="#f3f4f6"
        ).pack(
            side="left"
        )

        self.student_search = tk.Entry(
            search_frame,
            width=30
        )

        self.student_search.pack(
            side="left",
            padx=10
        )

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_students
        ).pack(
            side="left"
        )

        table_frame = tk.Frame(
            self.content
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "ID",
            "Name",
            "Gender",
            "DOB",
            "Phone",
            "Email",
            "Course",
            "Admission Date"
        )

        self.student_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.student_tree.heading(
                column,
                text=column
            )

            self.student_tree.column(
                column,
                width=120
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.student_tree.yview
        )

        self.student_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.student_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        action_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        action_frame.pack(
            pady=10
        )

        tk.Button(
            action_frame,
            text="Update Selected",
            width=18,
            command=self.update_student_window
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            action_frame,
            text="Delete Selected",
            width=18,
            command=self.delete_student
        ).pack(
            side="left",
            padx=5
        )

        self.load_students()

    def load_students(self, search=""):

        for item in self.student_tree.get_children():

            self.student_tree.delete(item)

        if search:

            query = """
            SELECT
                s.student_id,
                s.name,
                s.gender,
                s.dob,
                s.phone,
                s.email,
                c.course_name,
                s.admission_date

            FROM students s

            LEFT JOIN courses c
                ON s.course_id = c.course_id

            WHERE
                s.name LIKE %s
                OR s.phone LIKE %s
                OR s.email LIKE %s

            ORDER BY s.student_id
            """

            value = f"%{search}%"

            rows = self.execute_query(
                query,
                (value, value, value),
                fetch=True
            )

        else:

            query = """
            SELECT
                s.student_id,
                s.name,
                s.gender,
                s.dob,
                s.phone,
                s.email,
                c.course_name,
                s.admission_date

            FROM students s

            LEFT JOIN courses c
                ON s.course_id = c.course_id

            ORDER BY s.student_id
            """

            rows = self.execute_query(
                query,
                fetch=True
            )

        if rows:

            for row in rows:

                self.student_tree.insert(
                    "",
                    "end",
                    values=row
                )

    def search_students(self):

        search = self.student_search.get().strip()

        self.load_students(search)

    # =====================================================
    # ADD STUDENT
    # =====================================================

    def add_student_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Add Student"
        )

        window.geometry(
            "500x550"
        )

        tk.Label(
            window,
            text="Add Student",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack(
            padx=30
        )

        tk.Label(
            form,
            text="Name:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            pady=8
        )

        name_entry = tk.Entry(
            form,
            width=30
        )

        name_entry.grid(
            row=0,
            column=1
        )

        tk.Label(
            form,
            text="Gender:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=8
        )

        gender_combo = ttk.Combobox(
            form,
            values=[
                "Male",
                "Female",
                "Other"
            ],
            state="readonly",
            width=27
        )

        gender_combo.grid(
            row=1,
            column=1
        )

        tk.Label(
            form,
            text="DOB:"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            pady=8
        )

        dob_entry = tk.Entry(
            form,
            width=30
        )

        dob_entry.grid(
            row=2,
            column=1
        )

        tk.Label(
            form,
            text="YYYY-MM-DD"
        ).grid(
            row=2,
            column=2
        )

        tk.Label(
            form,
            text="Phone:"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            pady=8
        )

        phone_entry = tk.Entry(
            form,
            width=30
        )

        phone_entry.grid(
            row=3,
            column=1
        )

        tk.Label(
            form,
            text="Email:"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            pady=8
        )

        email_entry = tk.Entry(
            form,
            width=30
        )

        email_entry.grid(
            row=4,
            column=1
        )

        tk.Label(
            form,
            text="Course:"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            pady=8
        )

        course_combo = ttk.Combobox(
            form,
            state="readonly",
            width=27
        )

        course_combo.grid(
            row=5,
            column=1
        )

        courses = self.get_courses()

        course_map = {}

        for course_id, course_name in courses:

            display = f"{course_id} - {course_name}"

            course_map[display] = course_id

        course_combo["values"] = list(
            course_map.keys()
        )

        tk.Label(
            form,
            text="Admission Date:"
        ).grid(
            row=6,
            column=0,
            sticky="w",
            pady=8
        )

        admission_entry = tk.Entry(
            form,
            width=30
        )

        admission_entry.insert(
            0,
            datetime.now().strftime("%Y-%m-%d")
        )

        admission_entry.grid(
            row=6,
            column=1
        )

        def save_student():

            name = name_entry.get().strip()

            gender = gender_combo.get()

            dob = dob_entry.get().strip()

            phone = phone_entry.get().strip()

            email = email_entry.get().strip()

            course = course_combo.get()

            admission_date = admission_entry.get().strip()

            if not name:

                messagebox.showwarning(
                    "Validation",
                    "Name is required."
                )

                return

            if not phone.isdigit() or len(phone) != 10:

                messagebox.showwarning(
                    "Validation",
                    "Phone number must contain exactly 10 digits."
                )

                return

            if email and "@" not in email:

                messagebox.showwarning(
                    "Validation",
                    "Enter a valid email."
                )

                return

            if not course:

                messagebox.showwarning(
                    "Validation",
                    "Please select a course."
                )

                return

            course_id = course_map[course]

            try:

                if dob:

                    datetime.strptime(
                        dob,
                        "%Y-%m-%d"
                    )

                if admission_date:

                    datetime.strptime(
                        admission_date,
                        "%Y-%m-%d"
                    )

            except ValueError:

                messagebox.showwarning(
                    "Validation",
                    "Date must be YYYY-MM-DD."
                )

                return

            query = """
            INSERT INTO students
            (
                name,
                gender,
                dob,
                phone,
                email,
                course_id,
                admission_date
            )

            VALUES
            (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
            )
            """

            result = self.execute_query(
                query,
                (
                    name,
                    gender,
                    dob if dob else None,
                    phone,
                    email if email else None,
                    course_id,
                    admission_date if admission_date else None
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Student added successfully."
                )

                window.destroy()

                self.show_students()

        tk.Button(
            window,
            text="Save Student",
            width=20,
            command=save_student
        ).pack(
            pady=25
        )

    # =====================================================
    # UPDATE STUDENT
    # =====================================================

    def update_student_window(self):

        selected = self.student_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Selection",
                "Please select a student."
            )

            return

        values = self.student_tree.item(
            selected[0]
        )["values"]

        student_id = values[0]

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Update Student"
        )

        window.geometry(
            "500x550"
        )

        tk.Label(
            window,
            text="Update Student",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack()

        fields = [
            ("Name:", values[1]),
            ("DOB:", values[3] or ""),
            ("Phone:", values[4]),
            ("Email:", values[5] or ""),
            ("Admission Date:", values[7] or "")
        ]

        entries = {}

        for index, (label, value) in enumerate(fields):

            tk.Label(
                form,
                text=label
            ).grid(
                row=index,
                column=0,
                pady=8
            )

            entry = tk.Entry(
                form,
                width=30
            )

            entry.insert(
                0,
                value
            )

            entry.grid(
                row=index,
                column=1
            )

            entries[label] = entry

        # Gender
        gender_row = len(fields)

        tk.Label(
            form,
            text="Gender:"
        ).grid(
            row=gender_row,
            column=0,
            pady=8
        )

        gender_combo = ttk.Combobox(
            form,
            values=[
                "Male",
                "Female",
                "Other"
            ],
            state="readonly",
            width=27
        )

        gender_combo.set(
            values[2]
        )

        gender_combo.grid(
            row=gender_row,
            column=1
        )

        # Course
        course_row = gender_row + 1

        tk.Label(
            form,
            text="Course:"
        ).grid(
            row=course_row,
            column=0,
            pady=8
        )

        course_combo = ttk.Combobox(
            form,
            state="readonly",
            width=27
        )

        course_combo.grid(
            row=course_row,
            column=1
        )

        courses = self.get_courses()

        course_map = {}

        for course_id, course_name in courses:

            display = f"{course_id} - {course_name}"

            course_map[display] = course_id

        course_combo["values"] = list(
            course_map.keys()
        )

        for display in course_map:

            if values[6] == display.split(
                " - ",
                1
            )[1]:

                course_combo.set(
                    display
                )

        def update_student():

            name = entries["Name:"].get().strip()

            dob = entries["DOB:"].get().strip()

            phone = entries["Phone:"].get().strip()

            email = entries["Email:"].get().strip()

            admission_date = entries[
                "Admission Date:"
            ].get().strip()

            gender = gender_combo.get()

            course = course_combo.get()

            if not name:

                messagebox.showwarning(
                    "Validation",
                    "Name is required."
                )

                return

            if not phone.isdigit() or len(phone) != 10:

                messagebox.showwarning(
                    "Validation",
                    "Phone must contain exactly 10 digits."
                )

                return

            if not course:

                messagebox.showwarning(
                    "Validation",
                    "Please select a course."
                )

                return

            try:

                if dob:

                    datetime.strptime(
                        dob,
                        "%Y-%m-%d"
                    )

                if admission_date:

                    datetime.strptime(
                        admission_date,
                        "%Y-%m-%d"
                    )

            except ValueError:

                messagebox.showwarning(
                    "Validation",
                    "Date must be YYYY-MM-DD."
                )

                return

            course_id = course_map[course]

            query = """
            UPDATE students

            SET
                name = %s,
                gender = %s,
                dob = %s,
                phone = %s,
                email = %s,
                course_id = %s,
                admission_date = %s

            WHERE student_id = %s
            """

            result = self.execute_query(
                query,
                (
                    name,
                    gender,
                    dob if dob else None,
                    phone,
                    email if email else None,
                    course_id,
                    admission_date if admission_date else None,
                    student_id
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Student updated successfully."
                )

                window.destroy()

                self.show_students()

        tk.Button(
            window,
            text="Update Student",
            width=20,
            command=update_student
        ).pack(
            pady=25
        )

    # =====================================================
    # DELETE STUDENT
    # =====================================================

    def delete_student(self):

        selected = self.student_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Selection",
                "Please select a student."
            )

            return

        values = self.student_tree.item(
            selected[0]
        )["values"]

        student_id = values[0]

        name = values[1]

        confirm = messagebox.askyesno(
            "Delete Student",
            f"Are you sure you want to delete {name}?"
        )

        if not confirm:

            return

        query = """
        DELETE FROM students

        WHERE student_id = %s
        """

        result = self.execute_query(
            query,
            (student_id,)
        )

        if result:

            messagebox.showinfo(
                "Success",
                "Student deleted successfully."
            )

            self.show_students()

    # =====================================================
    # COURSES
    # =====================================================

    def get_courses(self):

        query = """
        SELECT
            course_id,
            course_name

        FROM courses

        ORDER BY course_name
        """

        return self.execute_query(
            query,
            fetch=True
        ) or []

    def show_courses(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Course Management",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=15
        )

        tk.Button(
            self.content,
            text="Add Course",
            width=18,
            command=self.add_course_window
        ).pack(
            pady=10
        )

        columns = (
            "ID",
            "Course Name",
            "Department"
        )

        self.course_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.course_tree.heading(
                column,
                text=column
            )

        self.course_tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.load_courses()

    def load_courses(self):

        for item in self.course_tree.get_children():

            self.course_tree.delete(item)

        query = """
        SELECT
            course_id,
            course_name,
            department

        FROM courses

        ORDER BY course_id
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                self.course_tree.insert(
                    "",
                    "end",
                    values=row
                )

    def add_course_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Add Course"
        )

        window.geometry(
            "450x300"
        )

        tk.Label(
            window,
            text="Add Course",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack()

        tk.Label(
            form,
            text="Course Name:"
        ).grid(
            row=0,
            column=0,
            pady=10
        )

        course_entry = tk.Entry(
            form,
            width=30
        )

        course_entry.grid(
            row=0,
            column=1
        )

        tk.Label(
            form,
            text="Department:"
        ).grid(
            row=1,
            column=0,
            pady=10
        )

        department_entry = tk.Entry(
            form,
            width=30
        )

        department_entry.grid(
            row=1,
            column=1
        )

        def save_course():

            course = course_entry.get().strip()

            department = department_entry.get().strip()

            if not course or not department:

                messagebox.showwarning(
                    "Validation",
                    "All fields are required."
                )

                return

            query = """
            INSERT INTO courses
            (
                course_name,
                department
            )

            VALUES
            (
                %s,
                %s
            )
            """

            result = self.execute_query(
                query,
                (
                    course,
                    department
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Course added successfully."
                )

                window.destroy()

                self.show_courses()

        tk.Button(
            window,
            text="Save Course",
            width=20,
            command=save_course
        ).pack(
            pady=20
        )

    # =====================================================
    # SUBJECTS
    # =====================================================

    def show_subjects(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Subject Management",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=15
        )

        tk.Button(
            self.content,
            text="Add Subject",
            width=18,
            command=self.add_subject_window
        ).pack(
            pady=10
        )

        columns = (
            "ID",
            "Subject Name",
            "Course"
        )

        self.subject_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.subject_tree.heading(
                column,
                text=column
            )

        self.subject_tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.load_subjects()

    def load_subjects(self):

        for item in self.subject_tree.get_children():

            self.subject_tree.delete(item)

        query = """
        SELECT
            s.subject_id,
            s.subject_name,
            c.course_name

        FROM subjects s

        JOIN courses c
            ON s.course_id = c.course_id

        ORDER BY s.subject_id
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                self.subject_tree.insert(
                    "",
                    "end",
                    values=row
                )

    def add_subject_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Add Subject"
        )

        window.geometry(
            "450x300"
        )

        tk.Label(
            window,
            text="Add Subject",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack()

        tk.Label(
            form,
            text="Subject Name:"
        ).grid(
            row=0,
            column=0,
            pady=10
        )

        subject_entry = tk.Entry(
            form,
            width=30
        )

        subject_entry.grid(
            row=0,
            column=1
        )

        tk.Label(
            form,
            text="Course:"
        ).grid(
            row=1,
            column=0,
            pady=10
        )

        course_combo = ttk.Combobox(
            form,
            state="readonly",
            width=27
        )

        course_combo.grid(
            row=1,
            column=1
        )

        courses = self.get_courses()

        course_map = {}

        for course_id, course_name in courses:

            display = f"{course_id} - {course_name}"

            course_map[display] = course_id

        course_combo["values"] = list(
            course_map.keys()
        )

        def save_subject():

            subject = subject_entry.get().strip()

            course = course_combo.get()

            if not subject:

                messagebox.showwarning(
                    "Validation",
                    "Subject name is required."
                )

                return

            if not course:

                messagebox.showwarning(
                    "Validation",
                    "Please select a course."
                )

                return

            course_id = course_map[course]

            query = """
            INSERT INTO subjects
            (
                subject_name,
                course_id
            )

            VALUES
            (
                %s,
                %s
            )
            """

            result = self.execute_query(
                query,
                (
                    subject,
                    course_id
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Subject added successfully."
                )

                window.destroy()

                self.show_subjects()

        tk.Button(
            window,
            text="Save Subject",
            width=20,
            command=save_subject
        ).pack(
            pady=20
        )

    # =====================================================
    # ATTENDANCE
    # =====================================================

    def show_attendance(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Attendance Management",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=10
        )

        tk.Button(
            self.content,
            text="Add / Update Attendance",
            width=25,
            command=self.attendance_window
        ).pack(
            pady=15
        )

        columns = (
            "ID",
            "Student",
            "Subject",
            "Total",
            "Attended",
            "Percentage"
        )

        self.attendance_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.attendance_tree.heading(
                column,
                text=column
            )

        self.attendance_tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.load_attendance()

    def load_attendance(self):

        for item in self.attendance_tree.get_children():

            self.attendance_tree.delete(item)

        query = """
        SELECT
            a.attendance_id,
            s.name,
            sub.subject_name,
            a.total_classes,
            a.attended_classes,

            ROUND(
                (
                    a.attended_classes /
                    a.total_classes
                ) * 100,
                2
            )

        FROM attendance a

        JOIN students s
            ON a.student_id = s.student_id

        JOIN subjects sub
            ON a.subject_id = sub.subject_id

        ORDER BY a.attendance_id
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                self.attendance_tree.insert(
                    "",
                    "end",
                    values=row
                )

    def attendance_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Attendance"
        )

        window.geometry(
            "500x400"
        )

        tk.Label(
            window,
            text="Attendance",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack()

        tk.Label(
            form,
            text="Student:"
        ).grid(
            row=0,
            column=0,
            pady=10
        )

        student_combo = ttk.Combobox(
            form,
            state="readonly",
            width=30
        )

        student_combo.grid(
            row=0,
            column=1
        )

        students = self.get_students()

        student_map = {}

        for student_id, name in students:

            display = f"{student_id} - {name}"

            student_map[display] = student_id

        student_combo["values"] = list(
            student_map.keys()
        )

        tk.Label(
            form,
            text="Subject:"
        ).grid(
            row=1,
            column=0,
            pady=10
        )

        subject_combo = ttk.Combobox(
            form,
            state="readonly",
            width=30
        )

        subject_combo.grid(
            row=1,
            column=1
        )

        subjects = self.get_subjects()

        subject_map = {}

        for subject_id, subject_name in subjects:

            display = f"{subject_id} - {subject_name}"

            subject_map[display] = subject_id

        subject_combo["values"] = list(
            subject_map.keys()
        )

        tk.Label(
            form,
            text="Total Classes:"
        ).grid(
            row=2,
            column=0,
            pady=10
        )

        total_entry = tk.Entry(
            form,
            width=33
        )

        total_entry.grid(
            row=2,
            column=1
        )

        tk.Label(
            form,
            text="Attended Classes:"
        ).grid(
            row=3,
            column=0,
            pady=10
        )

        attended_entry = tk.Entry(
            form,
            width=33
        )

        attended_entry.grid(
            row=3,
            column=1
        )

        def save_attendance():

            student = student_combo.get()

            subject = subject_combo.get()

            total = total_entry.get().strip()

            attended = attended_entry.get().strip()

            if not student or not subject:

                messagebox.showwarning(
                    "Validation",
                    "Select student and subject."
                )

                return

            try:

                total = int(total)

                attended = int(attended)

            except ValueError:

                messagebox.showwarning(
                    "Validation",
                    "Classes must be numbers."
                )

                return

            if total <= 0:

                messagebox.showwarning(
                    "Validation",
                    "Total classes must be greater than 0."
                )

                return

            if attended < 0 or attended > total:

                messagebox.showwarning(
                    "Validation",
                    "Attended classes must be between 0 and total classes."
                )

                return

            student_id = student_map[student]

            subject_id = subject_map[subject]

            query = """
            INSERT INTO attendance
            (
                student_id,
                subject_id,
                total_classes,
                attended_classes
            )

            VALUES
            (
                %s,
                %s,
                %s,
                %s
            )

            ON DUPLICATE KEY UPDATE

                total_classes =
                    VALUES(total_classes),

                attended_classes =
                    VALUES(attended_classes)
            """

            result = self.execute_query(
                query,
                (
                    student_id,
                    subject_id,
                    total,
                    attended
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Attendance saved successfully."
                )

                window.destroy()

                self.show_attendance()

        tk.Button(
            window,
            text="Save Attendance",
            width=20,
            command=save_attendance
        ).pack(
            pady=25
        )

    # =====================================================
    # MARKS
    # =====================================================

    def show_marks(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Marks Management",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=10
        )

        tk.Button(
            self.content,
            text="Add / Update Marks",
            width=25,
            command=self.marks_window
        ).pack(
            pady=15
        )

        columns = (
            "ID",
            "Student",
            "Subject",
            "Marks",
            "Total",
            "Exam Type",
            "Percentage"
        )

        self.marks_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.marks_tree.heading(
                column,
                text=column
            )

        self.marks_tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.load_marks()

    def load_marks(self):

        for item in self.marks_tree.get_children():

            self.marks_tree.delete(item)

        query = """
        SELECT
            m.mark_id,
            s.name,
            sub.subject_name,
            m.marks_obtained,
            m.total_marks,
            m.exam_type,

            ROUND(
                (
                    m.marks_obtained /
                    m.total_marks
                ) * 100,
                2
            )

        FROM marks m

        JOIN students s
            ON m.student_id = s.student_id

        JOIN subjects sub
            ON m.subject_id = sub.subject_id

        ORDER BY m.mark_id
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                self.marks_tree.insert(
                    "",
                    "end",
                    values=row
                )

    def marks_window(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Marks"
        )

        window.geometry(
            "500x450"
        )

        tk.Label(
            window,
            text="Marks",
            font=("Arial", 20, "bold")
        ).pack(
            pady=20
        )

        form = tk.Frame(
            window
        )

        form.pack()

        tk.Label(
            form,
            text="Student:"
        ).grid(
            row=0,
            column=0,
            pady=10
        )

        student_combo = ttk.Combobox(
            form,
            state="readonly",
            width=30
        )

        student_combo.grid(
            row=0,
            column=1
        )

        students = self.get_students()

        student_map = {}

        for student_id, name in students:

            display = f"{student_id} - {name}"

            student_map[display] = student_id

        student_combo["values"] = list(
            student_map.keys()
        )

        tk.Label(
            form,
            text="Subject:"
        ).grid(
            row=1,
            column=0,
            pady=10
        )

        subject_combo = ttk.Combobox(
            form,
            state="readonly",
            width=30
        )

        subject_combo.grid(
            row=1,
            column=1
        )

        subjects = self.get_subjects()

        subject_map = {}

        for subject_id, subject_name in subjects:

            display = f"{subject_id} - {subject_name}"

            subject_map[display] = subject_id

        subject_combo["values"] = list(
            subject_map.keys()
        )

        tk.Label(
            form,
            text="Marks Obtained:"
        ).grid(
            row=2,
            column=0,
            pady=10
        )

        marks_entry = tk.Entry(
            form,
            width=33
        )

        marks_entry.grid(
            row=2,
            column=1
        )

        tk.Label(
            form,
            text="Total Marks:"
        ).grid(
            row=3,
            column=0,
            pady=10
        )

        total_entry = tk.Entry(
            form,
            width=33
        )

        total_entry.grid(
            row=3,
            column=1
        )

        tk.Label(
            form,
            text="Exam Type:"
        ).grid(
            row=4,
            column=0,
            pady=10
        )

        exam_combo = ttk.Combobox(
            form,
            values=[
                "Internal",
                "Mid Term",
                "Final",
                "Practical"
            ],
            state="readonly",
            width=30
        )

        exam_combo.grid(
            row=4,
            column=1
        )

        def save_marks():

            student = student_combo.get()

            subject = subject_combo.get()

            marks = marks_entry.get().strip()

            total = total_entry.get().strip()

            exam_type = exam_combo.get()

            if not student or not subject or not exam_type:

                messagebox.showwarning(
                    "Validation",
                    "Please complete all selections."
                )

                return

            try:

                marks = float(marks)

                total = float(total)

            except ValueError:

                messagebox.showwarning(
                    "Validation",
                    "Marks must be numbers."
                )

                return

            if total <= 0:

                messagebox.showwarning(
                    "Validation",
                    "Total marks must be greater than 0."
                )

                return

            if marks < 0 or marks > total:

                messagebox.showwarning(
                    "Validation",
                    "Marks must be between 0 and total marks."
                )

                return

            student_id = student_map[student]

            subject_id = subject_map[subject]

            query = """
            INSERT INTO marks
            (
                student_id,
                subject_id,
                marks_obtained,
                total_marks,
                exam_type
            )

            VALUES
            (
                %s,
                %s,
                %s,
                %s,
                %s
            )

            ON DUPLICATE KEY UPDATE

                marks_obtained =
                    VALUES(marks_obtained),

                total_marks =
                    VALUES(total_marks)
            """

            result = self.execute_query(
                query,
                (
                    student_id,
                    subject_id,
                    marks,
                    total,
                    exam_type
                )
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Marks saved successfully."
                )

                window.destroy()

                self.show_marks()

        
        # Save Marks button
        tk.Button(
            window,
            text="Save Marks",
            width=20,
            font=("Arial", 11, "bold"),
            bg="green",
            fg="white",
            command=save_marks,
            cursor="hand2"
        ).pack(
            pady=25
        )

    # =====================================================
    # HELPER FUNCTIONS
    # =====================================================

    def get_students(self):

        query = """
        SELECT
            student_id,
            name

        FROM students

        ORDER BY name
        """

        return self.execute_query(
            query,
            fetch=True
        ) or []

    def get_subjects(self):

        query = """
        SELECT
            subject_id,
            subject_name

        FROM subjects

        ORDER BY subject_name
        """

        return self.execute_query(
            query,
            fetch=True
        ) or []

    # =====================================================
    # REPORTS
    # =====================================================

    def show_reports(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Reports & Analytics",
            font=("Arial", 22, "bold"),
            bg="#f3f4f6"
        ).pack(
            pady=20
        )

        button_frame = tk.Frame(
            self.content,
            bg="#f3f4f6"
        )

        button_frame.pack(
            pady=10
        )

        tk.Button(
            button_frame,
            text="Student Performance",
            width=22,
            command=self.student_performance_report
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        tk.Button(
            button_frame,
            text="Attendance Report",
            width=22,
            command=self.attendance_report
        ).grid(
            row=0,
            column=1,
            padx=5
        )

        tk.Button(
            button_frame,
            text="Subject Performance",
            width=22,
            command=self.subject_performance_report
        ).grid(
            row=0,
            column=2,
            padx=5
        )

        tk.Button(
            button_frame,
            text="Low Attendance",
            width=22,
            command=self.low_attendance_report
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=10
        )

        tk.Button(
            button_frame,
            text="Top Students",
            width=22,
            command=self.top_students_report
        ).grid(
            row=1,
            column=1,
            padx=5,
            pady=10
        )

        tk.Button(
            button_frame,
            text="Course Report",
            width=22,
            command=self.course_report
        ).grid(
            row=1,
            column=2,
            padx=5,
            pady=10
        )

    # =====================================================
    # STUDENT PERFORMANCE
    # =====================================================

    def student_performance_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Student Performance"
        )

        window.geometry(
            "800x500"
        )

        columns = (
            "Student",
            "Average Percentage"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        query = """
        SELECT
            s.name,

            ROUND(
                AVG(
                    (
                        m.marks_obtained /
                        m.total_marks
                    ) * 100
                ),
                2
            )

        FROM marks m

        JOIN students s
            ON m.student_id = s.student_id

        GROUP BY
            s.student_id,
            s.name

        ORDER BY
            AVG(
                m.marks_obtained /
                m.total_marks
            ) DESC
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=row
                )

    # =====================================================
    # ATTENDANCE REPORT
    # =====================================================

    def attendance_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Attendance Report"
        )

        window.geometry(
            "850x500"
        )

        columns = (
            "Student",
            "Subject",
            "Attendance %"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        query = """
        SELECT
            s.name,
            sub.subject_name,

            ROUND(
                (
                    a.attended_classes /
                    a.total_classes
                ) * 100,
                2
            )

        FROM attendance a

        JOIN students s
            ON a.student_id = s.student_id

        JOIN subjects sub
            ON a.subject_id = sub.subject_id

        ORDER BY
            s.name
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=row
                )

    # =====================================================
    # SUBJECT PERFORMANCE
    # =====================================================

    def subject_performance_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Subject Performance"
        )

        window.geometry(
            "850x500"
        )

        columns = (
            "Subject",
            "Average Percentage"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        query = """
        SELECT
            sub.subject_name,

            ROUND(
                AVG(
                    (
                        m.marks_obtained /
                        m.total_marks
                    ) * 100
                ),
                2
            )

        FROM marks m

        JOIN subjects sub
            ON m.subject_id = sub.subject_id

        GROUP BY
            sub.subject_id,
            sub.subject_name

        ORDER BY
            AVG(
                m.marks_obtained /
                m.total_marks
            ) DESC
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=row
                )

    # =====================================================
    # LOW ATTENDANCE
    # =====================================================

    def low_attendance_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Low Attendance Students"
        )

        window.geometry(
            "900x500"
        )

        columns = (
            "Student",
            "Subject",
            "Attendance %",
            "Status"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        query = """
        SELECT
            s.name,
            sub.subject_name,

            ROUND(
                (
                    a.attended_classes /
                    a.total_classes
                ) * 100,
                2
            ),

            'Below 75%'

        FROM attendance a

        JOIN students s
            ON a.student_id = s.student_id

        JOIN subjects sub
            ON a.subject_id = sub.subject_id

        WHERE
            (
                a.attended_classes /
                a.total_classes
            ) * 100 < 75

        ORDER BY
            s.name
        """

        rows = self.execute_query(
            query,
            fetch=True
        )

        if rows:

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=row
                )

    # =====================================================
    # TOP STUDENTS
    # =====================================================

    def top_students_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Top Students"
        )

        window.geometry(
            "800x500"
        )

        columns = (
            "Rank",
            "Student",
            "Average %"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        rows = self.get_top_students()

        if rows:

            for index, row in enumerate(
                rows,
                start=1
            ):

                tree.insert(
                    "",
                    "end",
                    values=(
                        index,
                        row[0],
                        row[1]
                    )
                )

    # =====================================================
    # COURSE REPORT
    # =====================================================

    def course_report(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Course Report"
        )

        window.geometry(
            "800x500"
        )

        columns = (
            "Course",
            "Students"
        )

        tree = ttk.Treeview(
            window,
            columns=columns,
            show="headings"
        )

        for column in columns:

            tree.heading(
                column,
                text=column
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        rows = self.get_students_by_course()

        if rows:

            for row in rows:

                tree.insert(
                    "",
                    "end",
                    values=row
                )