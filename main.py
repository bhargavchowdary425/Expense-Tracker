"""Tkinter GUI for the Expense Tracker application."""

from __future__ import annotations

import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

import budget
import category
import reports
import transaction
from database import initialize_database
from utils import ValidationError, format_money


class ExpenseTrackerApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        initialize_database()
        self.title("Expense Tracker")
        self.geometry("1080x700")
        self.minsize(940, 600)
        self.configure(bg="#f6f8fb")
        self._configure_style()
        self.category_lookup: dict[str, int] = {}
        self._build_ui()

    def _configure_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#f6f8fb")
        style.configure("Panel.TFrame", background="#ffffff")
        style.configure("TLabel", background="#f6f8fb", foreground="#172033", font=("Segoe UI", 10))
        style.configure("Panel.TLabel", background="#ffffff", foreground="#172033", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 22, "bold"), foreground="#182b49")
        style.configure("Metric.TLabel", font=("Segoe UI", 19, "bold"), foreground="#0f766e", background="#ffffff")
        style.configure("Muted.TLabel", foreground="#64748b", background="#ffffff")
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 7))
        style.configure("Accent.TButton", background="#0f766e", foreground="white")
        style.map("Accent.TButton", background=[("active", "#115e59")])
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _build_ui(self) -> None:
        header = ttk.Frame(self, padding=(18, 14))
        header.pack(fill="x")
        ttk.Label(header, text="Expense Tracker", style="Header.TLabel").pack(side="left")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        self.dashboard_tab = ttk.Frame(self.notebook, padding=18)
        self.transactions_tab = ttk.Frame(self.notebook, padding=18)
        self.categories_tab = ttk.Frame(self.notebook, padding=18)
        self.budgets_tab = ttk.Frame(self.notebook, padding=18)
        self.reports_tab = ttk.Frame(self.notebook, padding=18)

        self.notebook.add(self.dashboard_tab, text="Dashboard")
        self.notebook.add(self.transactions_tab, text="Transactions")
        self.notebook.add(self.categories_tab, text="Categories")
        self.notebook.add(self.budgets_tab, text="Budgets")
        self.notebook.add(self.reports_tab, text="Reports")

        self._build_dashboard()
        self._build_transactions()
        self._build_categories()
        self._build_budgets()
        self._build_reports()

    def _panel(self, parent: ttk.Frame, title: str) -> ttk.Frame:
        ttk.Label(parent, text=title, style="Header.TLabel").pack(anchor="w")
        panel = ttk.Frame(parent, style="Panel.TFrame", padding=16)
        panel.pack(fill="x", pady=(12, 8))
        panel.columnconfigure(1, weight=1)
        return panel

    def _field(self, parent: ttk.Frame, label: str, variable: tk.StringVar, row: int) -> None:
        ttk.Label(parent, text=label, style="Panel.TLabel").grid(row=row, column=0, sticky="w", pady=6)
        ttk.Entry(parent, textvariable=variable, width=34).grid(row=row, column=1, sticky="ew", padx=(12, 0), pady=6)

    def _table(self, parent: ttk.Frame, columns: tuple[str, ...], height: int = 12) -> ttk.Treeview:
        tree = ttk.Treeview(parent, columns=columns, show="headings", height=height)
        for column in columns:
            tree.heading(column, text=column.replace("_", " ").title())
            tree.column(column, width=120, anchor="center")
        tree.pack(fill="both", expand=True, pady=(12, 0))
        return tree

    def _fill_table(self, tree: ttk.Treeview, rows: list[dict]) -> None:
        tree.delete(*tree.get_children())
        columns = tree["columns"]
        for row in rows:
            tree.insert("", "end", values=[row.get(column, "") for column in columns])

    def _selected_id(self, tree: ttk.Treeview) -> int | None:
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Selection required", "Please select a row first.")
            return None
        return int(tree.item(selected[0], "values")[0])

    def _refresh_categories(self, selected_type: str = "") -> list[str]:
        rows = category.list_categories(selected_type)
        self.category_lookup = {row["name"]: int(row["category_id"]) for row in rows}
        return list(self.category_lookup.keys())

    def _build_dashboard(self) -> None:
        ttk.Label(self.dashboard_tab, text="Dashboard", style="Header.TLabel").pack(anchor="w")
        self.month_filter = tk.StringVar(value=date.today().strftime("%Y-%m"))
        filter_panel = ttk.Frame(self.dashboard_tab)
        filter_panel.pack(fill="x", pady=(12, 0))
        ttk.Label(filter_panel, text="Month").pack(side="left")
        ttk.Entry(filter_panel, textvariable=self.month_filter, width=12).pack(side="left", padx=8)
        ttk.Button(filter_panel, text="Refresh", command=self.refresh_all).pack(side="left")

        grid = ttk.Frame(self.dashboard_tab)
        grid.pack(fill="x", pady=18)
        self.metric_labels: dict[str, ttk.Label] = {}
        for index, (key, title) in enumerate([("income", "Income"), ("expense", "Expenses"), ("balance", "Balance")]):
            card = ttk.Frame(grid, style="Panel.TFrame", padding=20)
            card.grid(row=0, column=index, sticky="nsew", padx=8)
            grid.columnconfigure(index, weight=1)
            ttk.Label(card, text=title, style="Muted.TLabel").pack(anchor="w")
            label = ttk.Label(card, text="Rs. 0.00", style="Metric.TLabel")
            label.pack(anchor="w", pady=(8, 0))
            self.metric_labels[key] = label

        self.recent_tree = self._table(
            self.dashboard_tab,
            ("transaction_id", "date", "type", "category", "amount", "note"),
            height=8,
        )

    def _build_transactions(self) -> None:
        variables = {
            "date": tk.StringVar(value=date.today().strftime("%Y-%m-%d")),
            "type": tk.StringVar(value="Expense"),
            "category": tk.StringVar(),
            "amount": tk.StringVar(),
            "note": tk.StringVar(),
            "search": tk.StringVar(),
        }
        form = self._panel(self.transactions_tab, "Transaction Management")
        self._field(form, "Date", variables["date"], 0)
        ttk.Label(form, text="Type", style="Panel.TLabel").grid(row=1, column=0, sticky="w", pady=6)
        type_box = ttk.Combobox(form, textvariable=variables["type"], values=("Income", "Expense"), state="readonly")
        type_box.grid(row=1, column=1, sticky="ew", padx=(12, 0), pady=6)
        ttk.Label(form, text="Category", style="Panel.TLabel").grid(row=2, column=0, sticky="w", pady=6)
        category_box = ttk.Combobox(form, textvariable=variables["category"], state="readonly")
        category_box.grid(row=2, column=1, sticky="ew", padx=(12, 0), pady=6)
        self._field(form, "Amount", variables["amount"], 3)
        self._field(form, "Note", variables["note"], 4)
        ttk.Label(form, text="Date format: YYYY-MM-DD", style="Muted.TLabel").grid(row=5, column=0, columnspan=2, sticky="w")

        actions = ttk.Frame(form, style="Panel.TFrame")
        actions.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        self.transaction_tree = self._table(
            self.transactions_tab,
            ("transaction_id", "date", "type", "category", "amount", "note"),
        )

        def reload_categories(_event: object | None = None) -> None:
            values = self._refresh_categories(variables["type"].get())
            category_box.configure(values=values)
            if values and variables["category"].get() not in values:
                variables["category"].set(values[0])

        def refresh() -> None:
            rows = transaction.list_transactions(variables["search"].get())
            for row in rows:
                row["amount"] = format_money(row["amount"])
            self._fill_table(self.transaction_tree, rows)

        def clear_form() -> None:
            variables["date"].set(date.today().strftime("%Y-%m-%d"))
            variables["type"].set("Expense")
            reload_categories()
            variables["amount"].set("")
            variables["note"].set("")

        def add() -> None:
            try:
                category_id = self.category_lookup[variables["category"].get()]
                transaction.add_transaction(variables["date"].get(), variables["type"].get(), category_id, variables["amount"].get(), variables["note"].get())
                clear_form()
                self.refresh_all()
            except (ValidationError, KeyError) as exc:
                messagebox.showerror("Invalid transaction", str(exc))

        def update() -> None:
            transaction_id = self._selected_id(self.transaction_tree)
            if transaction_id is None:
                return
            try:
                category_id = self.category_lookup[variables["category"].get()]
                transaction.update_transaction(transaction_id, variables["date"].get(), variables["type"].get(), category_id, variables["amount"].get(), variables["note"].get())
                self.refresh_all()
            except (ValidationError, KeyError) as exc:
                messagebox.showerror("Invalid transaction", str(exc))

        def delete() -> None:
            transaction_id = self._selected_id(self.transaction_tree)
            if transaction_id is not None and messagebox.askyesno("Delete transaction", "Delete selected transaction?"):
                transaction.delete_transaction(transaction_id)
                self.refresh_all()

        def load_selected(_event: object) -> None:
            selected = self.transaction_tree.selection()
            if selected:
                values = self.transaction_tree.item(selected[0], "values")
                variables["date"].set(values[1])
                variables["type"].set(values[2])
                reload_categories()
                variables["category"].set(values[3])
                variables["amount"].set(str(values[4]).replace("Rs.", "").replace(",", "").strip())
                variables["note"].set(values[5])

        for text, command in [("Add", add), ("Update", update), ("Delete", delete), ("Clear", clear_form)]:
            ttk.Button(actions, text=text, command=command).pack(side="left", padx=(0, 8))
        ttk.Entry(actions, textvariable=variables["search"], width=24).pack(side="left", padx=(18, 8))
        ttk.Button(actions, text="Search", command=refresh).pack(side="left")
        type_box.bind("<<ComboboxSelected>>", reload_categories)
        self.transaction_tree.bind("<<TreeviewSelect>>", load_selected)
        reload_categories()

    def _build_categories(self) -> None:
        variables = {"name": tk.StringVar(), "type": tk.StringVar(value="Expense")}
        form = self._panel(self.categories_tab, "Category Management")
        self._field(form, "Category Name", variables["name"], 0)
        ttk.Label(form, text="Type", style="Panel.TLabel").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(form, textvariable=variables["type"], values=("Income", "Expense"), state="readonly").grid(
            row=1, column=1, sticky="ew", padx=(12, 0), pady=6
        )
        actions = ttk.Frame(form, style="Panel.TFrame")
        actions.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        self.category_tree = self._table(self.categories_tab, ("category_id", "name", "type"))

        def add() -> None:
            try:
                category.add_category(variables["name"].get(), variables["type"].get())
                variables["name"].set("")
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Category error", str(exc))

        ttk.Button(actions, text="Add Category", command=add).pack(side="left")

    def _build_budgets(self) -> None:
        variables = {"month": tk.StringVar(value=date.today().strftime("%Y-%m")), "amount": tk.StringVar()}
        form = self._panel(self.budgets_tab, "Budget Tracking")
        self._field(form, "Month", variables["month"], 0)
        self._field(form, "Budget Amount", variables["amount"], 1)
        ttk.Label(form, text="Month format: YYYY-MM", style="Muted.TLabel").grid(row=2, column=0, columnspan=2, sticky="w")
        actions = ttk.Frame(form, style="Panel.TFrame")
        actions.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        self.budget_tree = self._table(self.budgets_tab, ("budget_id", "month", "budget", "spent", "remaining"))

        def save() -> None:
            try:
                budget.set_budget(variables["month"].get(), variables["amount"].get())
                variables["amount"].set("")
                self.refresh_all()
            except ValidationError as exc:
                messagebox.showerror("Budget error", str(exc))

        ttk.Button(actions, text="Save Budget", command=save).pack(side="left")

    def _build_reports(self) -> None:
        ttk.Label(self.reports_tab, text="Monthly Reports", style="Header.TLabel").pack(anchor="w")
        ttk.Label(self.reports_tab, text="Expense by category for the selected dashboard month.").pack(anchor="w", pady=(8, 0))
        self.report_tree = self._table(self.reports_tab, ("category", "amount"), height=14)
        ttk.Button(self.reports_tab, text="Refresh Reports", command=self.refresh_all).pack(anchor="w", pady=(12, 0))
        self.refresh_all()

    def refresh_all(self) -> None:
        month = self.month_filter.get().strip() if hasattr(self, "month_filter") else ""
        summary = reports.dashboard_summary(month)
        if hasattr(self, "metric_labels"):
            for key, label in self.metric_labels.items():
                label.configure(text=format_money(summary[key]))

        if hasattr(self, "recent_tree"):
            recent = transaction.list_transactions(month=month)[:8]
            for row in recent:
                row["amount"] = format_money(row["amount"])
            self._fill_table(self.recent_tree, recent)

        if hasattr(self, "transaction_tree"):
            rows = transaction.list_transactions()
            for row in rows:
                row["amount"] = format_money(row["amount"])
            self._fill_table(self.transaction_tree, rows)

        if hasattr(self, "category_tree"):
            self._fill_table(self.category_tree, category.list_categories())

        if hasattr(self, "budget_tree"):
            budgets = budget.list_budgets()
            for row in budgets:
                row["budget"] = format_money(row["budget"])
                row["spent"] = format_money(row["spent"])
                row["remaining"] = format_money(row["remaining"])
            self._fill_table(self.budget_tree, budgets)

        if hasattr(self, "report_tree"):
            rows = reports.expense_by_category(month)
            for row in rows:
                row["amount"] = format_money(row["amount"])
            self._fill_table(self.report_tree, rows)


if __name__ == "__main__":
    app = ExpenseTrackerApp()
    app.mainloop()
