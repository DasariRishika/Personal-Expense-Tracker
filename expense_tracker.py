import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import matplotlib
matplotlib.rcParams['toolbar'] = 'None'  
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# -------- GUI Layer --------
class ExpenseTrackerApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Smart Expense Tracker")
        self.master.geometry("850x700")
        self.master.config(bg="#1e1e2f")

        self.username = ""
        self.currency = "₹"
        self.income_entered = False
        self.entries = []
        self.total_income = 0
        self.total_expense = 0

        self.create_login_screen()

    def _validate_numeric(self, new_value):
        if new_value == "":
            return True
        if new_value.count('.') > 1:
            return False
        return all(ch.isdigit() or ch == '.' for ch in new_value)

    def _validate_name(self, new_value):
        if new_value == "":
            return True
        return all(ch.isalpha() or ch == ' ' for ch in new_value)

    def make_button(self, parent, text, bg, hover_bg, command, font=("Arial", 12, "bold"), fg="white"):
        btn = tk.Label(parent, text=text, bg=bg, fg=fg, font=font,
                        padx=14, pady=8, cursor="pointinghand")
        btn.bind("<Button-1>", lambda e: command())
        btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg))
        return btn

    def make_entry(self, parent, width, validate_fn=None, font=("Arial", 12)):
        kwargs = dict(
            width=width, font=font, bg="#ffffff", fg="#1e1e2f",
            insertbackground="#1e1e2f", relief="flat",
            highlightthickness=2, highlightbackground="#888888",
            highlightcolor="#2196F3"
        )
        if validate_fn:
            entry = tk.Entry(parent, **kwargs)
            entry.config(validate="key", validatecommand=(parent.register(validate_fn), '%P'))
        else:
            entry = tk.Entry(parent, **kwargs)
        return entry

    def create_login_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        tk.Label(self.master, text="Enter Your Name", font=("Arial", 16), bg="#1e1e2f",
                 fg="white").pack(pady=15)
        self.name_entry = self.make_entry(self.master, width=20, font=("Arial", 14),
                                             validate_fn=self._validate_name)
        self.name_entry.pack(pady=5, ipady=4)

        tk.Label(self.master, text="Select Currency", font=("Arial", 14), bg="#1e1e2f",
                 fg="white").pack(pady=10)
        self.currency_var = tk.StringVar(value="₹")
        ttk.Combobox(self.master, textvariable=self.currency_var, values=["₹", "$"],
                     width=10).pack(pady=5)

        self.make_button(self.master, "Start Tracking", bg="#4CAF50", hover_bg="#43a047",
                         command=self.login_user).pack(pady=15)

    def login_user(self):
        self.username = self.name_entry.get().strip()
        self.currency = self.currency_var.get()
        if not self.username:
            messagebox.showerror("Error", "Name cannot be empty!")
            return
        self.create_main_screen()

    def create_main_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        tk.Label(self.master, text=f"Welcome, {self.username}!", font=("Arial", 18, "bold"),
                 bg="#1e1e2f", fg="white").pack(pady=15, side=tk.TOP)

        self.output_frame = tk.Frame(self.master, bg="#1e1e2f")
        self.output_frame.pack(pady=5, fill=tk.X, side=tk.TOP)

        self.entries_frame = tk.Frame(self.master, bg="#282c34")
        self.entries_frame.pack(pady=10, fill=tk.X, side=tk.BOTTOM)

        self.middle_frame = tk.Frame(self.master, bg="#1e1e2f")
        self.middle_frame.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

        if not self.income_entered:
            self.create_income_section()
        else:
            self.create_expense_section()

        self.update_summary()
        self.update_entries_list()

    def create_income_section(self):
        section = tk.Frame(self.middle_frame, bg="#333")
        section.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(section, text="Enter Total Income", bg="#333", fg="white", font=("Arial",
                 14)).grid(row=0, column=0, padx=10, pady=5)
        self.income_entry = self.make_entry(section, width=20, validate_fn=self._validate_numeric)
        self.income_entry.grid(row=0, column=1, padx=10, pady=5, ipady=4)

        self.make_button(section, "Submit Income", bg="#2196F3", hover_bg="#1e88e5",
                         command=self.submit_income, font=("Arial", 11, "bold")).grid(
            row=1, column=0, columnspan=2, pady=10)

    def submit_income(self):
        try:
            self.total_income = float(self.income_entry.get())
            self.income_entered = True
            self.create_main_screen()
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid income amount.")

    def create_expense_section(self):
        section = tk.Frame(self.middle_frame, bg="#444")
        section.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(section, text="Amount ({}):".format(self.currency), bg="#444",
                 fg="white").grid(row=0, column=0)
        self.exp_amount = self.make_entry(section, width=15, validate_fn=self._validate_numeric)
        self.exp_amount.grid(row=0, column=1, padx=5, pady=5, ipady=3)

        tk.Label(section, text="Category:", bg="#444", fg="white").grid(row=1, column=0)
        self.exp_category = self.make_entry(section, width=15)
        self.exp_category.grid(row=1, column=1, padx=5, pady=5, ipady=3)

        tk.Label(section, text="Date (DD/MM/YYYY):", bg="#444", fg="white").grid(row=2, column=0)

        date_frame = tk.Frame(section, bg="#444")
        date_frame.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        today = datetime.today()
        self.day_var = tk.StringVar(value=f"{today.day:02d}")
        self.month_var = tk.StringVar(value=f"{today.month:02d}")
        self.year_var = tk.StringVar(value=str(today.year))

        ttk.Combobox(date_frame, textvariable=self.day_var, width=3,
                     values=[f"{d:02d}" for d in range(1, 32)]).pack(side=tk.LEFT)
        tk.Label(date_frame, text="/", bg="#444", fg="white").pack(side=tk.LEFT)
        ttk.Combobox(date_frame, textvariable=self.month_var, width=3,
                     values=[f"{m:02d}" for m in range(1, 13)]).pack(side=tk.LEFT)
        tk.Label(date_frame, text="/", bg="#444", fg="white").pack(side=tk.LEFT)
        ttk.Combobox(date_frame, textvariable=self.year_var, width=5,
                     values=[str(y) for y in range(today.year - 10, today.year + 1)]).pack(side=tk.LEFT)

        # Inline red warning shown next to the date row instead of a popup.
        self.date_error_label = tk.Label(section, text="", bg="#444", fg="#ff5555",
                                            font=("Arial", 10))
        self.date_error_label.grid(row=2, column=2, padx=(8, 0), sticky="w")

        self.make_button(section, "Add Expense", bg="#ffffff", hover_bg="#e0e0e0",
                         command=self.add_expense, font=("Arial", 11, "bold"),
                         fg="black").grid(row=3, column=0, columnspan=2, pady=10)

        self.make_button(section, "Show Charts", bg="#ffffff", hover_bg="#e0e0e0",
                         command=self.show_charts, font=("Arial", 11, "bold"),
                         fg="black").grid(row=4, column=0, columnspan=2, pady=5)

    def add_expense(self):
        try:
            amt = float(self.exp_amount.get())
            cat = self.exp_category.get().strip()

            if not cat:
                raise ValueError("Category cannot be empty.")

            day_str = self.day_var.get().strip()
            month_str = self.month_var.get().strip()
            year_str = self.year_var.get().strip()

            date_obj = None
            if (day_str.isdigit() and month_str.isdigit() and year_str.isdigit()
                    and len(year_str) == 4):
                day_i, month_i, year_i = int(day_str), int(month_str), int(year_str)
                if 1 <= day_i <= 31 and 1 <= month_i <= 12:
                    try:
                        # datetime() enforces real calendar rules (e.g. rejects
                        # 31/02/2026 since February never has 31 days).
                        date_obj = datetime(year_i, month_i, day_i)
                    except ValueError:
                        date_obj = None

            if date_obj is None:
                self.date_error_label.config(
                    text="Invalid date (day 1-31, month 1-12, 4-digit year)")
                return

            today_date = datetime.today().date()
            earliest_date = today_date.replace(year=today_date.year - 10)
            if date_obj.date() > today_date:
                self.date_error_label.config(text="Date cannot be in the future")
                return
            if date_obj.date() < earliest_date:
                self.date_error_label.config(text="Date cannot be more than 10 years ago")
                return

            self.date_error_label.config(text="")
            date = date_obj.strftime("%Y-%m-%d")

            entry = {"amount": amt, "category": cat, "date": date}
            self.entries.append(entry)
            self.total_expense += amt

            self.exp_amount.delete(0, tk.END)
            self.exp_category.delete(0, tk.END)

            self.update_summary()
            self.update_entries_list()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def update_summary(self):
        for widget in self.output_frame.winfo_children():
            widget.destroy()

        savings = self.total_income - self.total_expense

        tk.Label(self.output_frame, text=f"Total Income: {self.currency}{self.total_income:.2f}",
                 bg="#1e1e2f", fg="lightgreen", font=("Arial", 14)).pack(pady=2)
        tk.Label(self.output_frame, text=f"Total Expenses: {self.currency}{self.total_expense:.2f}",
                 bg="#1e1e2f", fg="tomato", font=("Arial", 14)).pack(pady=2)
        tk.Label(self.output_frame, text=f"Savings: {self.currency}{savings:.2f}",
                 bg="#1e1e2f", fg="skyblue", font=("Arial", 14, "bold")).pack(pady=2)

    def update_entries_list(self):
        for widget in self.entries_frame.winfo_children():
            widget.destroy()

        if self.entries:
            tk.Label(self.entries_frame, text="Previous Entries:", bg="#282c34", fg="white",
                     font=("Arial", 12, "bold")).pack(pady=(5, 2))
            for e in self.entries[-5:]:
                tk.Label(self.entries_frame,
                         text=f"{e['date']} - {e['category']} - {self.currency}{e['amount']:.2f}",
                         bg="#282c34", fg="white").pack()

    def show_charts(self):
        expenses_by_cat = {}
        for e in self.entries:
            expenses_by_cat[e['category']] = expenses_by_cat.get(e['category'], 0) + e['amount']

        savings = max(0, self.total_income - self.total_expense)
        self.chart_figs = []
        self.chart_titles = []

        if expenses_by_cat:
            total_exp = sum(expenses_by_cat.values())
            sorted_cats = sorted(expenses_by_cat.items(), key=lambda kv: kv[1], reverse=True)

            main_cats, other_total = [], 0.0
            for cat, amt in sorted_cats:
                if total_exp > 0 and (amt / total_exp) < 0.03:
                    other_total += amt
                else:
                    main_cats.append((cat, amt))
            if other_total > 0:
                main_cats.append(("Other", other_total))

            labels = [c for c, _ in main_cats]
            sizes = [a for _, a in main_cats]
            alternating_pairs = ["#8fd7d7", "#00b0be", "#ff8ca1", "#f45f74",
                                    "#bdd373", "#98c127", "#ffcd8e", "#ffb255"]
            colors = [alternating_pairs[i % len(alternating_pairs)] for i in range(len(labels))]

            fig1 = Figure(figsize=(7, 5))
            fig1.patch.set_facecolor('white')
            ax = fig1.add_subplot(111)
            ax.set_facecolor('white')
            ax.set_title(
                f"Total Spent: {self.currency}{total_exp:.0f}",
                color="#1e1e2f", fontsize=13, fontweight='bold', pad=15
            )

            def label_always(pct):
                return f"{pct:.1f}%"

            wedges, _, autotexts = ax.pie(
                sizes, autopct=label_always, startangle=140, colors=colors,
                pctdistance=0.7, wedgeprops=dict(edgecolor='white', linewidth=3)
            )
            for t in autotexts:
                t.set_color("#1e1e2f")
                t.set_fontweight("bold")
                t.set_fontsize(10)
            ax.axis("equal")

            legend = ax.legend(wedges, labels, title="Category", loc="center left",
                      bbox_to_anchor=(1, 0, 0.4, 1), frameon=False, labelcolor="#1e1e2f")
            legend.get_title().set_color("#1e1e2f")
            fig1.tight_layout()

            self.chart_figs.append(fig1)
            self.chart_titles.append("Expense Breakdown by Category")

        fig_savings = Figure(figsize=(6, 5))
        fig_savings.patch.set_facecolor('white')
        ax_s = fig_savings.add_subplot(111)
        ax_s.set_facecolor('white')
        ax_s.set_title(
            f"Total Income: {self.currency}{self.total_income:.0f}",
            color="#1e1e2f", fontsize=13, fontweight='bold', pad=15
        )

        income_total = self.total_income if self.total_income > 0 else 1
        savings_labels = ["Savings", "Expenses"]
        savings_sizes = [savings, self.total_expense]
        savings_colors = ["#8fd7d7", "#bdd373"]  

        wedges_s, _, autotexts_s = ax_s.pie(
            savings_sizes, autopct="%1.1f%%", startangle=90, colors=savings_colors,
            pctdistance=0.7, wedgeprops=dict(edgecolor='white', linewidth=3)
        )
        for t in autotexts_s:
            t.set_color("#1e1e2f")
            t.set_fontweight("bold")
            t.set_fontsize(11)
        ax_s.axis("equal")

        legend_s = ax_s.legend(wedges_s, savings_labels, loc="lower center",
                                 bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False,
                                 labelcolor="#1e1e2f")
        fig_savings.tight_layout()

        self.chart_figs.append(fig_savings)
        self.chart_titles.append("Income Overview: Savings vs Expenses")

        labels = ["Income", "Expenses", "Savings"]
        values = [self.total_income, self.total_expense, savings]
        colors = ["#00b0be", "#ffb255", "#98c127"]  

        max_val = max(values) if max(values) > 0 else 1
        headroom = max_val * 0.12  

        fig2 = Figure(figsize=(7, 5))
        fig2.patch.set_facecolor('white')
        ax2 = fig2.add_subplot(111)
        ax2.set_facecolor('white')
        ax2.bar(labels, values, color=colors)
        for i, v in enumerate(values):
            ax2.text(i, v + max_val * 0.02, f"{self.currency}{v:.2f}", ha='center',
                       fontweight='bold', color="#1e1e2f")
        ax2.set_ylim(0, max_val + headroom)
        ax2.tick_params(colors="#1e1e2f")
        for spine in ax2.spines.values():
            spine.set_color("#cccccc")
        fig2.tight_layout()

        self.chart_figs.append(fig2)
        self.chart_titles.append("Financial Overview")

        self.open_chart_window()

    def open_chart_window(self):
        win = tk.Toplevel(self.master)
        win.title("Charts")
        win.geometry("780x650")
        win.config(bg="#1e1e2f")

        self.chart_index = 0

        self.chart_title_label = tk.Label(win, text=self.chart_titles[0],
                                            font=("Arial", 14, "bold"), bg="#1e1e2f", fg="white")
        self.chart_title_label.pack(pady=(10, 0))

        self.chart_canvas_frame = tk.Frame(win, bg="#1e1e2f")
        self.chart_canvas_frame.pack(fill=tk.BOTH, expand=True)

        nav_frame = tk.Frame(win, bg="#1e1e2f")
        nav_frame.pack(pady=10)

        self.make_button(nav_frame, "Previous", bg="#555", hover_bg="#666",
                         command=self.prev_chart, font=("Arial", 11, "bold")).pack(
            side=tk.LEFT, padx=10)
        self.make_button(nav_frame, "Next", bg="#2196F3", hover_bg="#1e88e5",
                         command=self.next_chart, font=("Arial", 11, "bold")).pack(
            side=tk.LEFT, padx=10)

        self.render_chart()

    def render_chart(self):
        for widget in self.chart_canvas_frame.winfo_children():
            widget.destroy()

        fig = self.chart_figs[self.chart_index]
        self.chart_title_label.config(text=self.chart_titles[self.chart_index])

        canvas = FigureCanvasTkAgg(fig, master=self.chart_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def next_chart(self):
        self.chart_index = (self.chart_index + 1) % len(self.chart_figs)
        self.render_chart()

    def prev_chart(self):
        self.chart_index = (self.chart_index - 1) % len(self.chart_figs)
        self.render_chart()


# ---------- Run the App ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()