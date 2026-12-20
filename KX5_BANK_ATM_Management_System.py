import tkinter as tk
from datetime import datetime
import random


# ============================================================
# KX5 BANK
# ATM MANAGEMENT SYSTEM
# Final Visual Version
# No Database
# ============================================================


# ============================================================
# COLORS — KX5 BANK ATM MANAGEMENT SYSTEM
# Modern Banking / FinTech Theme
# ============================================================

# Main Background
BG = "#071A2B"              # Deep Navy
BG_DARK = "#04111D"         # Dark Navy
BG_LIGHT = "#0B2438"        # Soft Navy

# Cards / Panels
CARD = "#0D2A43"            # Banking Blue
CARD_LIGHT = "#123A5A"      # Lighter Blue
CARD_DARK = "#081D30"       # Dark Input / Card
CARD_HOVER = "#164A70"      # Hover Blue

# Primary Accent
ACCENT = "#00C2FF"          # Bright Cyan
ACCENT_DARK = "#0099CC"     # Dark Cyan
ACCENT_LIGHT = "#4DD9FF"    # Light Cyan

# Secondary Blue
BLUE = "#1877D2"
BLUE_LIGHT = "#3B9CFF"

# Success
GREEN = "#20C997"           # Emerald Green
GREEN_LIGHT = "#5CE0B5"
GREEN_DARK = "#15966F"

# Warning
YELLOW = "#FFC857"          # Warm Gold
YELLOW_LIGHT = "#FFD978"

# Error / Cancel
RED = "#FF5C5C"             # Soft Red
RED_LIGHT = "#FF8585"
RED_DARK = "#D93636"

# Text
WHITE = "#F8FAFC"           # Clean White
LIGHT = "#D7E3F0"           # Soft Light Text
MUTED = "#7C93A8"           # Muted Text
TEXT_PRIMARY = "#F8FAFC"
TEXT_SECONDARY = "#B8C7D9"
TEXT_DARK = "#071A2B"

# Borders
BORDER = "#1E4A68"
BORDER_LIGHT = "#2C668C"

# Buttons
BUTTON = "#123A5A"
BUTTON_HOVER = "#1877D2"
BUTTON_TEXT = "#F8FAFC"

# Input Fields
INPUT_BG = "#081D30"
INPUT_BORDER = "#285777"
INPUT_FOCUS = "#00C2FF"

# ATM-specific colors
ATM_GREEN = "#20C997"
ATM_BLUE = "#1877D2"
ATM_CYAN = "#00C2FF"

# Overlay / Shadow
SHADOW = "#030C14"
OVERLAY = "#061522"
# ============================================================
# DEMO CUSTOMER DATA
# ============================================================

customers = {

    "100001": {
        "name": "Rahim Ahmed",
        "phone": "01700000000",
        "address": "Dhaka, Bangladesh",
        "pin": "1234",
        "balance": 10000.00,
        "status": "Active"
    },

    "100002": {
        "name": "Karim Hasan",
        "phone": "01800000000",
        "address": "Chittagong, Bangladesh",
        "pin": "5678",
        "balance": 5000.00,
        "status": "Active"
    },

    "100003": {
        "name": "Nusrat Jahan",
        "phone": "01900000000",
        "address": "Sylhet, Bangladesh",
        "pin": "1111",
        "balance": 15000.00,
        "status": "Active"
    }
}


# ============================================================
# TRANSACTIONS
# ============================================================

transactions = []


# ============================================================
# ADMIN LOGIN
# ============================================================

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# ============================================================
# CURRENT SESSION
# ============================================================

current_account = None


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def clear_window(root):

    for widget in root.winfo_children():
        widget.destroy()


def generate_transaction_id():

    return (
        "TXN"
        + datetime.now().strftime("%Y%m%d%H%M%S")
        + str(random.randint(10, 99))
    )


def add_transaction(
    account,
    transaction_type,
    amount,
    description
):

    transactions.append({

        "id": generate_transaction_id(),

        "account": account,

        "type": transaction_type,

        "amount": amount,

        "description": description,

        "date": datetime.now().strftime(
            "%d-%m-%Y %I:%M %p"
        )
    })


def masked_account(account):

    return "**** **** " + account[-4:]


def create_button(
    parent,
    text,
    command,
    width=20,
    height=2,
    bg=CARD_LIGHT
):

    return tk.Button(

        parent,

        text=text,

        command=command,

        width=width,

        height=height,

        bg=bg,

        fg=WHITE,

        activebackground=ACCENT,

        activeforeground=BG,

        font=("Segoe UI", 10, "bold"),

        relief="flat",

        bd=0,

        cursor="hand2"
    )


# ============================================================
# CUSTOM GRAPHICAL POPUP
# ============================================================

def custom_popup(
    root,
    title,
    message,
    popup_type="info",
    button_text="CONTINUE"
):

    if popup_type == "success":

        icon = "✓"
        icon_color = GREEN

    elif popup_type == "error":

        icon = "×"
        icon_color = RED

    elif popup_type == "warning":

        icon = "!"
        icon_color = YELLOW

    elif popup_type == "security":

        icon = "🔐"
        icon_color = ACCENT

    else:

        icon = "i"
        icon_color = ACCENT

    popup = tk.Toplevel(root)

    popup.title(title)

    popup.geometry("500x440")

    popup.resizable(False, False)

    popup.configure(
        bg=BG
    )

    popup.transient(root)

    popup.grab_set()

    # Center popup

    popup.update_idletasks()

    width = popup.winfo_width()
    height = popup.winfo_height()

    screen_width = popup.winfo_screenwidth()
    screen_height = popup.winfo_screenheight()

    x = int(
        (screen_width - width) / 2
    )

    y = int(
        (screen_height - height) / 2
    )

    popup.geometry(
        f"{width}x{height}+{x}+{y}"
    )

    # Main card

    card = tk.Frame(

        popup,

        bg=CARD
    )

    card.pack(

        fill="both",

        expand=True,

        padx=8,

        pady=8
    )

    # Icon

    icon_frame = tk.Frame(

        card,

        bg=BG,

        width=85,

        height=85
    )

    icon_frame.pack(
        pady=(25, 12)
    )

    icon_frame.pack_propagate(
        False
    )

    tk.Label(

        icon_frame,

        text=icon,

        bg=BG,

        fg=icon_color,

        font=("Segoe UI", 36, "bold")

    ).pack(
        expand=True
    )

    # Title

    tk.Label(

        card,

        text=title.upper(),

        bg=CARD,

        fg=icon_color,

        font=("Segoe UI", 17, "bold")

    ).pack(
        pady=5
    )

    # Message

    tk.Label(

        card,

        text=message,

        bg=CARD,

        fg=LIGHT,

        font=("Segoe UI", 10),

        justify="center",

        wraplength=420

    ).pack(
        pady=15
    )

    # Button

    create_button(

        card,

        button_text,

        popup.destroy,

        width=22,

        height=2,

        bg=icon_color

    ).pack(
        pady=15
    )

    popup.bind(
        "<Return>",
        lambda event: popup.destroy()
    )

    popup.bind(
        "<Escape>",
        lambda event: popup.destroy()
    )

    popup.protocol(

        "WM_DELETE_WINDOW",

        popup.destroy
    )


# ============================================================
# CUSTOM CONFIRMATION POPUP
# ============================================================

def confirmation_popup(
    root,
    title,
    message,
    confirm_text="CONFIRM",
    cancel_text="CANCEL"
):

    result = {
        "value": False
    }

    popup = tk.Toplevel(root)

    popup.title(title)

    popup.geometry("520x400")

    popup.resizable(False, False)

    popup.configure(
        bg=BG
    )

    popup.transient(root)

    popup.grab_set()

    # Center

    popup.update_idletasks()

    width = popup.winfo_width()
    height = popup.winfo_height()

    x = (
        popup.winfo_screenwidth()
        - width
    ) // 2

    y = (
        popup.winfo_screenheight()
        - height
    ) // 2

    popup.geometry(
        f"+{x}+{y}"
    )

    card = tk.Frame(

        popup,

        bg=CARD
    )

    card.pack(

        fill="both",

        expand=True,

        padx=8,

        pady=8
    )

    tk.Label(

        card,

        text="🔄",

        bg=CARD,

        fg=ACCENT,

        font=("Segoe UI Emoji", 38)

    ).pack(
        pady=(25, 5)
    )

    tk.Label(

        card,

        text=title.upper(),

        bg=CARD,

        fg=ACCENT,

        font=("Segoe UI", 17, "bold")

    ).pack(
        pady=5
    )

    tk.Label(

        card,

        text=message,

        bg=CARD,

        fg=LIGHT,

        font=("Segoe UI", 10),

        justify="center",

        wraplength=430

    ).pack(
        pady=15
    )

    button_frame = tk.Frame(

        card,

        bg=CARD
    )

    button_frame.pack(
        pady=15
    )

    def confirm():

        result["value"] = True

        popup.destroy()

    def cancel():

        result["value"] = False

        popup.destroy()

    tk.Button(

        button_frame,

        text=cancel_text,

        command=cancel,

        width=15,

        height=2,

        bg=RED,

        fg=WHITE,

        activebackground=RED_DARK,

        font=("Segoe UI", 9, "bold"),

        relief="flat",

        cursor="hand2"

    ).pack(

        side="left",

        padx=8
    )

    tk.Button(

        button_frame,

        text=confirm_text,

        command=confirm,

        width=15,

        height=2,

        bg=GREEN,

        fg=BG,

        activebackground=WHITE,

        font=("Segoe UI", 9, "bold"),

        relief="flat",

        cursor="hand2"

    ).pack(

        side="left",

        padx=8
    )

    popup.protocol(

        "WM_DELETE_WINDOW",

        cancel
    )

    popup.wait_window()

    return result["value"]


# ============================================================
# MAIN APPLICATION
# ============================================================

class ATMApp:

    def __init__(self, root):

        self.root = root

        # ----------------------------------------------------
        # WINDOW
        # ----------------------------------------------------

        self.root.title(
            "KX5 BANK - ATM MANAGEMENT SYSTEM"
        )

        self.root.geometry(
            "1100x700"
        )

        self.root.minsize(
            900,
            600
        )

        self.root.resizable(
            True,
            True
        )

        self.root.configure(
            bg=BG
        )

        # Fullscreen

        self.fullscreen = False

        self.root.bind(

            "<F11>",

            self.toggle_fullscreen
        )

        self.root.bind(

            "<Escape>",

            self.exit_fullscreen
        )

        # Start

        self.show_welcome()

    # ========================================================
    # FULLSCREEN
    # ========================================================

    def toggle_fullscreen(
        self,
        event=None
    ):

        self.fullscreen = not self.fullscreen

        self.root.attributes(

            "-fullscreen",

            self.fullscreen
        )

    def exit_fullscreen(
        self,
        event=None
    ):

        self.fullscreen = False

        self.root.attributes(

            "-fullscreen",

            False
        )

    # ========================================================
    # HEADER
    # ========================================================

    def create_header(
        self,
        title,
        subtitle=""
    ):

        frame = tk.Frame(

            self.root,

            bg=BG
        )

        frame.pack(

            fill="x",

            pady=(18, 5)
        )

        tk.Label(

            frame,

            text="🏦  KX5 BANK",

            bg=BG,

            fg=ACCENT,

            font=("Segoe UI", 23, "bold")

        ).pack()

        tk.Label(

            frame,

            text=title,

            bg=BG,

            fg=WHITE,

            font=("Segoe UI", 17, "bold")

        ).pack(
            pady=(4, 0)
        )

        if subtitle:

            tk.Label(

                frame,

                text=subtitle,

                bg=BG,

                fg=LIGHT,

                font=("Segoe UI", 9)

            ).pack()

    # ========================================================
    # FOOTER
    # ========================================================

    def footer(self):

        tk.Label(

            self.root,

            text=(
                "KX5 BANK  •  Secure ATM Service  •  "
                "F11 Fullscreen  •  Esc Exit Fullscreen"
            ),

            bg=BG,

            fg=MUTED,

            font=("Segoe UI", 8)

        ).pack(

            side="bottom",

            pady=8
        )

    # ========================================================
    # WELCOME
    # ========================================================

    def show_welcome(self):

        clear_window(
            self.root
        )

        main = tk.Frame(

            self.root,

            bg=BG
        )

        main.pack(

            fill="both",

            expand=True
        )

        # Left section

        left = tk.Frame(

            main,

            bg=BG
        )

        left.pack(

            side="left",

            fill="both",

            expand=True
        )

        tk.Label(

            left,

            text="🏦",

            bg=BG,

            fg=ACCENT,

            font=("Segoe UI Emoji", 65)

        ).pack(
            pady=(70, 5)
        )

        tk.Label(

            left,

            text="KX5 BANK",

            bg=BG,

            fg=WHITE,

            font=("Segoe UI", 32, "bold")

        ).pack()

        tk.Label(

            left,

            text="ATM MANAGEMENT SYSTEM",

            bg=BG,

            fg=ACCENT,

            font=("Segoe UI", 13, "bold")

        ).pack(
            pady=5
        )

        tk.Label(

            left,

            text="Secure  •  Fast  •  Convenient",

            bg=BG,

            fg=LIGHT,

            font=("Segoe UI", 11)

        ).pack(
            pady=8
        )

        tk.Label(

            left,

            text=datetime.now().strftime(
                "%A, %d %B %Y"
            ),

            bg=BG,

            fg=LIGHT,

            font=("Segoe UI", 10)

        ).pack(
            pady=15
        )

        # Right login card

        card = tk.Frame(

            main,

            bg=CARD,

            width=390,

            height=480
        )

        card.pack(

            side="right",

            padx=70,

            pady=70
        )

        card.pack_propagate(
            False
        )

        tk.Label(

            card,

            text="WELCOME",

            bg=CARD,

            fg=WHITE,

            font=("Segoe UI", 25, "bold")

        ).pack(
            pady=(50, 10)
        )

        tk.Label(

            card,

            text="Select your access type",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 10)

        ).pack(
            pady=5
        )

        create_button(

            card,

            "👤   CUSTOMER LOGIN",

            self.user_login,

            width=26,

            height=2,

            bg=ACCENT

        ).pack(
            pady=18
        )

        create_button(

            card,

            "👨‍💼   ADMIN LOGIN",

            self.admin_login,

            width=26,

            height=2

        ).pack(
            pady=8
        )

        tk.Button(

            card,

            text="EXIT",

            command=self.root.destroy,

            width=18,

            height=2,

            bg=RED,

            fg=WHITE,

            activebackground=RED_DARK,

            font=("Segoe UI", 9, "bold"),

            relief="flat",

            cursor="hand2"

        ).pack(
            pady=20
        )

        self.footer()

    # ========================================================
    # USER LOGIN
    # ========================================================

    def user_login(self):

        clear_window(
            self.root
        )

        self.create_header(

            "CUSTOMER LOGIN",

            "Enter your account number and PIN"
        )

        # Main card

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=25
        )

        card.pack(
            pady=15
        )

        # Account

        tk.Label(

            card,

            text="ACCOUNT NUMBER",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            pady=5
        )

        account_entry = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 15),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        account_entry.pack(
            ipady=8
        )

        # PIN

        tk.Label(

            card,

            text="PIN",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            pady=(15, 5)
        )

        pin_display = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 15),

            justify="center",

            show="●",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        pin_display.pack(
            ipady=8
        )

        # Login function

        def login():

            global current_account

            account = account_entry.get().strip()

            pin = pin_display.get().strip()

            if account not in customers:

                custom_popup(

                    self.root,

                    "Login Failed",

                    "The account number you entered\n"
                    "does not exist.",

                    "error"
                )

                return

            customer = customers[account]

            if customer["status"] == "Locked":

                custom_popup(

                    self.root,

                    "Account Locked",

                    "This account has been locked.\n\n"
                    "Please contact the bank administrator.",

                    "error"
                )

                return

            if pin != customer["pin"]:

                custom_popup(

                    self.root,

                    "Invalid PIN",

                    "The PIN you entered is incorrect.\n\n"
                    "Please try again.",

                    "error"
                )

                return

            current_account = account

            custom_popup(

                self.root,

                "Login Successful",

                f"Welcome back, {customer['name']}!\n\n"
                f"Account: {masked_account(account)}",

                "success"
            )

            self.user_dashboard()

        # Login button

        create_button(

            card,

            "🔐  LOGIN",

            login,

            width=25,

            height=2,

            bg=ACCENT

        ).pack(
            pady=18
        )

        # Demo information

        tk.Label(

            self.root,

            text=(
                "Demo: Account 100001  •  PIN 1234"
            ),

            bg=BG,

            fg=MUTED,

            font=("Segoe UI", 8)

        ).pack(
            pady=3
        )

        tk.Button(

            self.root,

            text="← Back to Home",

            command=self.show_welcome,

            bg=BG,

            fg=LIGHT,

            activebackground=BG,

            activeforeground=WHITE,

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2"

        ).pack()

        self.footer()

    # ========================================================
    # USER DASHBOARD
    # ========================================================

    def user_dashboard(self):

        clear_window(
            self.root
        )

        customer = customers[
            current_account
        ]

        # Top bar

        top = tk.Frame(

            self.root,

            bg=CARD,

            height=80
        )

        top.pack(

            fill="x"
        )

        top.pack_propagate(
            False
        )

        tk.Label(

            top,

            text="🏦 KX5 BANK",

            bg=CARD,

            fg=ACCENT,

            font=("Segoe UI", 20, "bold")

        ).pack(

            side="left",

            padx=30
        )

        right = tk.Frame(

            top,

            bg=CARD
        )

        right.pack(

            side="right",

            padx=30
        )

        tk.Label(

            right,

            text=f"Welcome, {customer['name']}",

            bg=CARD,

            fg=WHITE,

            font=("Segoe UI", 10, "bold")

        ).pack()

        tk.Label(

            right,

            text=masked_account(
                current_account
            ),

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 8)

        ).pack()

        # Balance area

        balance_area = tk.Frame(

            self.root,

            bg=BG
        )

        balance_area.pack(

            fill="x",

            padx=40,

            pady=25
        )

        balance_card = tk.Frame(

            balance_area,

            bg=CARD,

            padx=30,

            pady=18
        )

        balance_card.pack(

            side="left",

            fill="x",

            expand=True,

            padx=(0, 10)
        )

        tk.Label(

            balance_card,

            text="AVAILABLE BALANCE",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            anchor="w"
        )

        tk.Label(

            balance_card,

            text=f"৳ {customer['balance']:,.2f}",

            bg=CARD,

            fg=GREEN,

            font=("Segoe UI", 26, "bold")

        ).pack(
            anchor="w"
        )

        account_card = tk.Frame(

            balance_area,

            bg=CARD,

            padx=30,

            pady=18
        )

        account_card.pack(

            side="right",

            fill="x",

            expand=True,

            padx=(10, 0)
        )

        tk.Label(

            account_card,

            text="ACCOUNT STATUS",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            anchor="w"
        )

        tk.Label(

            account_card,

            text="●  ACTIVE",

            bg=CARD,

            fg=GREEN,

            font=("Segoe UI", 18, "bold")

        ).pack(
            anchor="w"
        )

        # Menu title

        tk.Label(

            self.root,

            text="BANKING SERVICES",

            bg=BG,

            fg=WHITE,

            font=("Segoe UI", 13, "bold")

        ).pack(
            pady=(0, 8)
        )

        # Menu

        menu = tk.Frame(

            self.root,

            bg=BG
        )

        menu.pack()

        buttons = [

            (
                "💰\nBALANCE",
                self.balance_inquiry
            ),

            (
                "💵\nWITHDRAW",
                self.withdraw
            ),

            (
                "💳\nDEPOSIT",
                self.deposit
            ),

            (
                "🔄\nTRANSFER",
                self.transfer
            ),

            (
                "📋\nSTATEMENT",
                self.statement
            ),

            (
                "🔐\nCHANGE PIN",
                self.change_pin
            )

        ]

        for index, (
            text,
            command
        ) in enumerate(buttons):

            button = tk.Button(

                menu,

                text=text,

                command=command,

                width=18,

                height=4,

                bg=CARD_LIGHT,

                fg=WHITE,

                activebackground=ACCENT,

                activeforeground=BG,

                font=("Segoe UI", 10, "bold"),

                relief="flat",

                cursor="hand2"
            )

            button.grid(

                row=index // 3,

                column=index % 3,

                padx=8,

                pady=7
            )

        # Logout

        tk.Button(

            self.root,

            text="🚪  LOGOUT",

            command=self.logout,

            width=22,

            height=2,

            bg=RED,

            fg=WHITE,

            activebackground=RED_DARK,

            font=("Segoe UI", 9, "bold"),

            relief="flat",

            cursor="hand2"

        ).pack(
            pady=12
        )

        self.footer()

    # ========================================================
    # BALANCE
    # ========================================================

    def balance_inquiry(self):

        customer = customers[
            current_account
        ]

        custom_popup(

            self.root,

            "Balance Inquiry",

            f"AVAILABLE BALANCE\n\n"
            f"৳ {customer['balance']:,.2f}\n\n"
            f"Account\n"
            f"{masked_account(current_account)}\n\n"
            f"Status: {customer['status']}",

            "info",

            "DONE"
        )

    # ========================================================
    # WITHDRAW
    # ========================================================

    def withdraw(self):

        clear_window(
            self.root
        )

        self.create_header(

            "CASH WITHDRAWAL",

            "Select a quick amount or enter your own"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=25
        )

        card.pack(
            pady=15
        )

        tk.Label(

            card,

            text="QUICK WITHDRAWAL",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 10, "bold")

        ).pack(
            pady=8
        )

        quick = tk.Frame(

            card,

            bg=CARD
        )

        quick.pack()

        amounts = [
            500,
            1000,
            2000,
            5000
        ]

        for i, amount in enumerate(amounts):

            create_button(

                quick,

                f"৳ {amount:,}",

                lambda a=amount:
                self.process_withdraw(a),

                width=13,

                height=2

            ).grid(

                row=i // 2,

                column=i % 2,

                padx=7,

                pady=7
            )

        tk.Label(

            card,

            text="CUSTOM AMOUNT",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 10, "bold")

        ).pack(
            pady=(18, 5)
        )

        entry = tk.Entry(

            card,

            width=27,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        entry.pack(
            ipady=7
        )

        def custom_withdraw():

            try:

                amount = float(
                    entry.get()
                )

                self.process_withdraw(
                    amount
                )

            except ValueError:

                custom_popup(

                    self.root,

                    "Invalid Amount",

                    "Please enter a valid numeric amount.",

                    "error"
                )

        create_button(

            card,

            "💵  WITHDRAW MONEY",

            custom_withdraw,

            width=25,

            bg=ACCENT

        ).pack(
            pady=18
        )

        self.back_to_dashboard()

    # ========================================================
    # PROCESS WITHDRAW
    # ========================================================

    def process_withdraw(
        self,
        amount
    ):

        customer = customers[
            current_account
        ]

        if amount <= 0:

            custom_popup(

                self.root,

                "Invalid Amount",

                "The withdrawal amount must be greater than zero.",

                "error"
            )

            return

        if amount % 100 != 0:

            custom_popup(

                self.root,

                "Invalid Amount",

                "ATM accepts amounts in multiples of ৳100.",

                "warning"
            )

            return

        if amount > customer["balance"]:

            custom_popup(

                self.root,

                "Insufficient Balance",

                f"Requested: ৳ {amount:,.2f}\n\n"
                f"Available: ৳ {customer['balance']:,.2f}",

                "error"
            )

            return

        old_balance = customer["balance"]

        customer["balance"] -= amount

        add_transaction(

            current_account,

            "WITHDRAW",

            amount,

            "Cash withdrawal"
        )

        custom_popup(

            self.root,

            "Transaction Successful",

            f"CASH WITHDRAWAL\n\n"
            f"Amount Withdrawn\n"
            f"৳ {amount:,.2f}\n\n"
            f"Available Balance\n"
            f"৳ {customer['balance']:,.2f}\n\n"
            f"Transaction ID\n"
            f"{transactions[-1]['id']}",

            "success",

            "DONE"
        )

        self.user_dashboard()

    # ========================================================
    # DEPOSIT
    # ========================================================

    def deposit(self):

        clear_window(
            self.root
        )

        self.create_header(

            "CASH DEPOSIT",

            "Enter the amount you want to deposit"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=45,

            pady=35
        )

        card.pack(
            pady=30
        )

        tk.Label(

            card,

            text="DEPOSIT AMOUNT",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 10, "bold")

        ).pack()

        entry = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 16),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        entry.pack(
            ipady=8,

            pady=12
        )

        def make_deposit():

            try:

                amount = float(
                    entry.get()
                )

            except ValueError:

                custom_popup(

                    self.root,

                    "Invalid Amount",

                    "Please enter a valid numeric amount.",

                    "error"
                )

                return

            if amount <= 0:

                custom_popup(

                    self.root,

                    "Invalid Amount",

                    "Deposit amount must be greater than zero.",

                    "error"
                )

                return

            customer = customers[
                current_account
            ]

            old_balance = customer["balance"]

            customer["balance"] += amount

            add_transaction(

                current_account,

                "DEPOSIT",

                amount,

                "Cash deposit"
            )

            custom_popup(

                self.root,

                "Deposit Successful",

                f"CASH DEPOSIT\n\n"
                f"Amount Deposited\n"
                f"৳ {amount:,.2f}\n\n"
                f"Previous Balance\n"
                f"৳ {old_balance:,.2f}\n\n"
                f"New Balance\n"
                f"৳ {customer['balance']:,.2f}\n\n"
                f"Transaction ID\n"
                f"{transactions[-1]['id']}",

                "success",

                "DONE"
            )

            self.user_dashboard()

        create_button(

            card,

            "💳  DEPOSIT MONEY",

            make_deposit,

            width=25,

            bg=GREEN

        ).pack(
            pady=15
        )

        self.back_to_dashboard()

    # ========================================================
    # TRANSFER
    # ========================================================

    def transfer(self):

        clear_window(
            self.root
        )

        self.create_header(

            "FUND TRANSFER",

            "Transfer money securely to another account"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=25
        )

        card.pack(
            pady=15
        )

        tk.Label(

            card,

            text="RECEIVER ACCOUNT",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack()

        receiver = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        receiver.pack(
            ipady=7,

            pady=8
        )

        receiver_info = tk.Label(

            card,

            text="",

            bg=CARD,

            fg=GREEN,

            font=("Segoe UI", 9, "bold")
        )

        receiver_info.pack()

        def verify():

            account = receiver.get().strip()

            if account in customers:

                if account == current_account:

                    receiver_info.config(

                        text="You cannot transfer to yourself.",

                        fg=RED
                    )

                else:

                    receiver_info.config(

                        text=(
                            "✓ "
                            + customers[account]["name"]
                            + " verified"
                        ),

                        fg=GREEN
                    )

            else:

                receiver_info.config(

                    text="Account not found.",

                    fg=RED
                )

        create_button(

            card,

            "VERIFY ACCOUNT",

            verify,

            width=20,

            height=1
        ).pack(
            pady=8
        )

        tk.Label(

            card,

            text="TRANSFER AMOUNT",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            pady=(12, 5)
        )

        amount_entry = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        amount_entry.pack(
            ipady=7
        )

        def transfer_money():

            receiver_account = (
                receiver.get().strip()
            )

            try:

                amount = float(
                    amount_entry.get()
                )

            except ValueError:

                custom_popup(

                    self.root,

                    "Invalid Amount",

                    "Please enter a valid transfer amount.",

                    "error"
                )

                return

            if receiver_account not in customers:

                custom_popup(

                    self.root,

                    "Account Not Found",

                    "The receiver account does not exist.",

                    "error"
                )

                return

            if receiver_account == current_account:

                custom_popup(

                    self.root,

                    "Invalid Transfer",

                    "You cannot transfer money to your own account.",

                    "warning"
                )

                return

            if amount <= 0:

                custom_popup(

                    self.root,

                    "Invalid Amount",

                    "Transfer amount must be greater than zero.",

                    "error"
                )

                return

            sender = customers[
                current_account
            ]

            receiver_customer = customers[
                receiver_account
            ]

            if amount > sender["balance"]:

                custom_popup(

                    self.root,

                    "Insufficient Balance",

                    f"Requested: ৳ {amount:,.2f}\n\n"
                    f"Available: ৳ {sender['balance']:,.2f}",

                    "error"
                )

                return

            confirm = confirmation_popup(

                self.root,

                "Confirm Transfer",

                f"From\n"
                f"{masked_account(current_account)}\n\n"

                f"To\n"
                f"{receiver_customer['name']}\n\n"

                f"Amount\n"
                f"৳ {amount:,.2f}\n\n"

                f"Do you want to continue?",

                "CONFIRM TRANSFER",

                "CANCEL"
            )

            if not confirm:
                return

            sender["balance"] -= amount

            receiver_customer["balance"] += amount

            add_transaction(

                current_account,

                "TRANSFER",

                amount,

                f"Transfer to {receiver_account}"
            )

            add_transaction(

                receiver_account,

                "RECEIVED",

                amount,

                f"Received from {current_account}"
            )

            custom_popup(

                self.root,

                "Transfer Successful",

                f"FUND TRANSFER\n\n"
                f"Amount\n"
                f"৳ {amount:,.2f}\n\n"
                f"Receiver\n"
                f"{receiver_customer['name']}\n\n"
                f"New Balance\n"
                f"৳ {sender['balance']:,.2f}\n\n"
                f"Transaction ID\n"
                f"{transactions[-2]['id']}",

                "success",

                "DONE"
            )

            self.user_dashboard()

        create_button(

            card,

            "🔄  TRANSFER MONEY",

            transfer_money,

            width=25,

            bg=ACCENT
        ).pack(
            pady=18
        )

        self.back_to_dashboard()

    # ========================================================
    # MINI STATEMENT
    # ========================================================

    def statement(self):

        clear_window(
            self.root
        )

        self.create_header(

            "MINI STATEMENT",

            "Your recent banking transactions"
        )

        frame = tk.Frame(

            self.root,

            bg=CARD
        )

        frame.pack(

            fill="both",

            expand=True,

            padx=30,

            pady=10
        )

        account_transactions = [

            t for t in transactions

            if t["account"]
            == current_account
        ]

        if not account_transactions:

            tk.Label(

                frame,

                text="No transactions yet.",

                bg=CARD,

                fg=LIGHT,

                font=("Segoe UI", 13)

            ).pack(
                pady=80
            )

        else:

            headers = [

                "DATE",
                "TYPE",
                "AMOUNT",
                "DESCRIPTION"

            ]

            for col, text in enumerate(headers):

                tk.Label(

                    frame,

                    text=text,

                    bg=CARD_LIGHT,

                    fg=WHITE,

                    font=("Segoe UI", 8, "bold"),

                    width=22,

                    pady=8

                ).grid(

                    row=0,

                    column=col,

                    padx=1
                )

            recent = (
                account_transactions[-8:]
                [::-1]
            )

            for row, t in enumerate(

                recent,

                start=1
            ):

                values = [

                    t["date"],

                    t["type"],

                    f"৳ {t['amount']:,.2f}",

                    t["description"]
                ]

                for col, value in enumerate(values):

                    if t["type"] in (
                        "DEPOSIT",
                        "RECEIVED"
                    ):

                        color = GREEN

                    elif t["type"] in (
                        "WITHDRAW",
                        "TRANSFER"
                    ):

                        color = YELLOW

                    else:

                        color = WHITE

                    tk.Label(

                        frame,

                        text=value,

                        bg=CARD,

                        fg=color,

                        font=("Segoe UI", 8),

                        width=22,

                        pady=7
                    ).grid(

                        row=row,

                        column=col,

                        padx=1
                    )

        self.back_to_dashboard()

    # ========================================================
    # CHANGE PIN
    # ========================================================

    def change_pin(self):

        clear_window(
            self.root
        )

        self.create_header(

            "CHANGE PIN",

            "Keep your PIN private and secure"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=25
        )

        card.pack(
            pady=20
        )

        tk.Label(

            card,

            text="CURRENT PIN",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack()

        old_pin = tk.Entry(

            card,

            show="●",

            width=25,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        old_pin.pack(
            ipady=7,

            pady=7
        )

        tk.Label(

            card,

            text="NEW PIN",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")

        ).pack(
            pady=(10, 0)
        )

        new_pin = tk.Entry(

            card,

            show="●",

            width=25,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        new_pin.pack(
            ipady=7,

            pady=7
        )

        def update_pin():

            customer = customers[
                current_account
            ]

            old = old_pin.get().strip()

            new = new_pin.get().strip()

            if old != customer["pin"]:

                custom_popup(

                    self.root,

                    "Incorrect PIN",

                    "Your current PIN is incorrect.",

                    "error"
                )

                return

            if (
                len(new) != 4
                or not new.isdigit()
            ):

                custom_popup(

                    self.root,

                    "Invalid PIN",

                    "Your new PIN must contain exactly 4 digits.",

                    "warning"
                )

                return

            if old == new:

                custom_popup(

                    self.root,

                    "Invalid PIN",

                    "The new PIN must be different from the current PIN.",

                    "warning"
                )

                return

            customer["pin"] = new

            custom_popup(

                self.root,

                "PIN Changed",

                "Your PIN has been changed successfully.\n\n"
                "Please remember your new PIN.",

                "security",

                "DONE"
            )

            self.user_dashboard()

        create_button(

            card,

            "🔐  UPDATE PIN",

            update_pin,

            width=23,

            bg=ACCENT
        ).pack(
            pady=18
        )

        self.back_to_dashboard()

    # ========================================================
    # ADMIN LOGIN
    # ========================================================

    def admin_login(self):

        clear_window(
            self.root
        )

        self.create_header(

            "ADMIN LOGIN",

            "Authorized personnel only"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=45,

            pady=30
        )

        card.pack(
            pady=20
        )

        tk.Label(

            card,

            text="USERNAME",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")
        ).pack()

        username = tk.Entry(

            card,

            width=28,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        username.pack(
            ipady=7,

            pady=8
        )

        tk.Label(

            card,

            text="PASSWORD",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")
        ).pack(
            pady=(10, 0)
        )

        password = tk.Entry(

            card,

            show="●",

            width=28,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        password.pack(
            ipady=7,

            pady=8
        )

        def login():

            if (

                username.get()
                == ADMIN_USERNAME

                and

                password.get()
                == ADMIN_PASSWORD
            ):

                custom_popup(

                    self.root,

                    "Admin Login",

                    "Administrator authentication successful.",

                    "success"
                )

                self.admin_dashboard()

            else:

                custom_popup(

                    self.root,

                    "Access Denied",

                    "Invalid administrator username or password.",

                    "error"
                )

        create_button(

            card,

            "👨‍💼  ADMIN LOGIN",

            login,

            width=25,

            bg=ACCENT
        ).pack(
            pady=18
        )

        tk.Label(

            self.root,

            text="Demo: admin / admin123",

            bg=BG,

            fg=MUTED,

            font=("Segoe UI", 8)
        ).pack()

        tk.Button(

            self.root,

            text="← Back to Home",

            command=self.show_welcome,

            bg=BG,

            fg=LIGHT,

            activebackground=BG,

            activeforeground=WHITE,

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2"
        ).pack()

        self.footer()

    # ========================================================
    # ADMIN DASHBOARD
    # ========================================================

    def admin_dashboard(self):

        clear_window(
            self.root
        )

        self.create_header(

            "ADMIN CONTROL CENTER",

            "Customer and transaction management"
        )

        # Statistics

        stats = tk.Frame(

            self.root,

            bg=BG
        )

        stats.pack(

            fill="x",

            padx=30,

            pady=10
        )

        total_customers = len(
            customers
        )

        total_balance = sum(

            c["balance"]

            for c in customers.values()
        )

        total_transactions = len(
            transactions
        )

        statistics = [

            (
                "👥",
                "CUSTOMERS",
                total_customers,
                ACCENT
            ),

            (
                "💰",
                "TOTAL BALANCE",
                f"৳ {total_balance:,.0f}",
                GREEN
            ),

            (
                "🔄",
                "TRANSACTIONS",
                total_transactions,
                YELLOW
            )
        ]

        for i, (
            icon,
            title,
            value,
            color
        ) in enumerate(statistics):

            card = tk.Frame(

                stats,

                bg=CARD,

                width=280,

                height=115
            )

            card.grid(

                row=0,

                column=i,

                padx=8
            )

            card.pack_propagate(
                False
            )

            tk.Label(

                card,

                text=icon,

                bg=CARD,

                fg=color,

                font=("Segoe UI Emoji", 20)
            ).pack(
                pady=(10, 0)
            )

            tk.Label(

                card,

                text=title,

                bg=CARD,

                fg=LIGHT,

                font=("Segoe UI", 8, "bold")
            ).pack()

            tk.Label(

                card,

                text=str(value),

                bg=CARD,

                fg=WHITE,

                font=("Segoe UI", 14, "bold")
            ).pack()

        # Admin menu

        menu = tk.Frame(

            self.root,

            bg=BG
        )

        menu.pack(
            pady=20
        )

        admin_buttons = [

            (
                "➕  ADD CUSTOMER",
                self.add_customer
            ),

            (
                "👥  VIEW CUSTOMERS",
                self.view_customers
            ),

            (
                "✏️  UPDATE CUSTOMER",
                self.update_customer
            ),

            (
                "🗑️  DELETE CUSTOMER",
                self.delete_customer
            ),

            (
                "📊  TRANSACTION REPORT",
                self.admin_transactions
            )
        ]

        for i, (
            text,
            command
        ) in enumerate(admin_buttons):

            create_button(

                menu,

                text,

                command,

                width=25
            ).grid(

                row=i // 2,

                column=i % 2,

                padx=8,

                pady=7
            )

        tk.Button(

            self.root,

            text="🚪  LOGOUT",

            command=self.show_welcome,

            width=22,

            height=2,

            bg=RED,

            fg=WHITE,

            activebackground=RED_DARK,

            font=("Segoe UI", 9, "bold"),

            relief="flat",

            cursor="hand2"
        ).pack(
            pady=8
        )

        self.footer()

    # ========================================================
    # ADD CUSTOMER
    # ========================================================

    def add_customer(self):

        clear_window(
            self.root
        )

        self.create_header(

            "ADD NEW CUSTOMER",

            "Create a new ATM account"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=30,

            pady=18
        )

        card.pack(
            pady=5
        )

        fields = [

            "Account Number",

            "Customer Name",

            "Phone",

            "Address",

            "PIN",

            "Initial Balance"
        ]

        entries = {}

        for field in fields:

            tk.Label(

                card,

                text=field.upper(),

                bg=CARD,

                fg=LIGHT,

                font=("Segoe UI", 8, "bold")
            ).pack()

            entry = tk.Entry(

                card,

                width=35,

                font=("Segoe UI", 10),

                bg=CARD_DARK,

                fg=WHITE,

                insertbackground=WHITE,

                relief="flat"
            )

            entry.pack(

                ipady=4,

                pady=3
            )

            entries[field] = entry

        def save():

            account = entries[
                "Account Number"
            ].get().strip()

            name = entries[
                "Customer Name"
            ].get().strip()

            phone = entries[
                "Phone"
            ].get().strip()

            address = entries[
                "Address"
            ].get().strip()

            pin = entries[
                "PIN"
            ].get().strip()

            try:

                balance = float(

                    entries[
                        "Initial Balance"
                    ].get()
                )

            except ValueError:

                balance = -1

            if not account or not name or not pin:

                custom_popup(

                    self.root,

                    "Missing Information",

                    "Please fill in all required fields.",

                    "error"
                )

                return

            if account in customers:

                custom_popup(

                    self.root,

                    "Account Exists",

                    "This account number already exists.",

                    "error"
                )

                return

            if (
                len(pin) != 4
                or not pin.isdigit()
            ):

                custom_popup(

                    self.root,

                    "Invalid PIN",

                    "PIN must contain exactly 4 digits.",

                    "warning"
                )

                return

            if balance < 0:

                custom_popup(

                    self.root,

                    "Invalid Balance",

                    "Please enter a valid initial balance.",

                    "error"
                )

                return

            customers[account] = {

                "name": name,

                "phone": phone,

                "address": address,

                "pin": pin,

                "balance": balance,

                "status": "Active"
            }

            custom_popup(

                self.root,

                "Account Created",

                f"Customer account created successfully.\n\n"
                f"Account Number\n"
                f"{account}\n\n"
                f"Customer\n"
                f"{name}",

                "success",

                "DONE"
            )

            self.admin_dashboard()

        create_button(

            card,

            "➕  CREATE ACCOUNT",

            save,

            width=25,

            bg=GREEN
        ).pack(
            pady=10
        )

        self.admin_back()

    # ========================================================
    # VIEW CUSTOMERS
    # ========================================================

    def view_customers(self):

        clear_window(
            self.root
        )

        self.create_header(

            "CUSTOMER DETAILS",

            "All registered ATM accounts"
        )

        frame = tk.Frame(

            self.root,

            bg=CARD
        )

        frame.pack(

            fill="both",

            expand=True,

            padx=30,

            pady=10
        )

        headers = [

            "ACCOUNT",
            "NAME",
            "PHONE",
            "BALANCE",
            "STATUS"
        ]

        for col, text in enumerate(headers):

            tk.Label(

                frame,

                text=text,

                bg=CARD_LIGHT,

                fg=WHITE,

                font=("Segoe UI", 8, "bold"),

                width=18,

                pady=8
            ).grid(

                row=0,

                column=col,

                padx=1
            )

        for row, (
            account,
            customer
        ) in enumerate(

            customers.items(),

            start=1
        ):

            values = [

                account,

                customer["name"],

                customer["phone"],

                f"৳ {customer['balance']:,.2f}",

                customer["status"]
            ]

            for col, value in enumerate(values):

                color = (

                    GREEN

                    if value == "Active"

                    else RED
                )

                tk.Label(

                    frame,

                    text=value,

                    bg=CARD,

                    fg=(
                        color
                        if col == 4
                        else WHITE
                    ),

                    font=("Segoe UI", 8),

                    width=18,

                    pady=7
                ).grid(

                    row=row,

                    column=col,

                    padx=1
                )

        self.admin_back()

    # ========================================================
    # UPDATE CUSTOMER
    # ========================================================

    def update_customer(self):

        clear_window(
            self.root
        )

        self.create_header(

            "UPDATE CUSTOMER",

            "Modify customer information"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=25
        )

        card.pack(
            pady=20
        )

        fields = [

            "ACCOUNT NUMBER",

            "NEW NAME",

            "NEW PHONE"
        ]

        entries = []

        for field in fields:

            tk.Label(

                card,

                text=field,

                bg=CARD,

                fg=LIGHT,

                font=("Segoe UI", 9, "bold")
            ).pack()

            entry = tk.Entry(

                card,

                width=30,

                font=("Segoe UI", 12),

                justify="center",

                bg=CARD_DARK,

                fg=WHITE,

                insertbackground=WHITE,

                relief="flat"
            )

            entry.pack(

                ipady=6,

                pady=7
            )

            entries.append(entry)

        account_entry = entries[0]

        name_entry = entries[1]

        phone_entry = entries[2]

        def update():

            account = account_entry.get().strip()

            if account not in customers:

                custom_popup(

                    self.root,

                    "Account Not Found",

                    "The specified customer account does not exist.",

                    "error"
                )

                return

            if name_entry.get().strip():

                customers[account]["name"] = (
                    name_entry.get().strip()
                )

            if phone_entry.get().strip():

                customers[account]["phone"] = (
                    phone_entry.get().strip()
                )

            custom_popup(

                self.root,

                "Updated Successfully",

                "Customer information has been updated.",

                "success"
            )

            self.admin_dashboard()

        create_button(

            card,

            "✏️  UPDATE CUSTOMER",

            update,

            width=25,

            bg=ACCENT
        ).pack(
            pady=15
        )

        self.admin_back()

    # ========================================================
    # DELETE CUSTOMER
    # ========================================================

    def delete_customer(self):

        clear_window(
            self.root
        )

        self.create_header(

            "DELETE CUSTOMER",

            "Remove an ATM customer account"
        )

        card = tk.Frame(

            self.root,

            bg=CARD,

            padx=40,

            pady=30
        )

        card.pack(
            pady=30
        )

        tk.Label(

            card,

            text="ACCOUNT NUMBER",

            bg=CARD,

            fg=LIGHT,

            font=("Segoe UI", 9, "bold")
        ).pack()

        entry = tk.Entry(

            card,

            width=30,

            font=("Segoe UI", 14),

            justify="center",

            bg=CARD_DARK,

            fg=WHITE,

            insertbackground=WHITE,

            relief="flat"
        )

        entry.pack(

            ipady=7,

            pady=10
        )

        def delete():

            account = entry.get().strip()

            if account not in customers:

                custom_popup(

                    self.root,

                    "Account Not Found",

                    "The account you entered does not exist.",

                    "error"
                )

                return

            customer = customers[account]

            confirm = confirmation_popup(

                self.root,

                "Delete Customer",

                f"Account\n"
                f"{account}\n\n"
                f"Customer\n"
                f"{customer['name']}\n\n"
                f"Are you sure you want to delete this account?",

                "DELETE ACCOUNT",

                "CANCEL"
            )

            if not confirm:
                return

            del customers[account]

            custom_popup(

                self.root,

                "Account Deleted",

                "The customer account has been deleted successfully.",

                "success"
            )

            self.admin_dashboard()

        create_button(

            card,

            "🗑️  DELETE ACCOUNT",

            delete,

            width=23,

            bg=RED
        ).pack(
            pady=15
        )

        self.admin_back()

    # ========================================================
    # ADMIN TRANSACTION REPORT
    # ========================================================

    def admin_transactions(self):

        clear_window(
            self.root
        )

        self.create_header(

            "TRANSACTION REPORT",

            "System-wide transaction history"
        )

        frame = tk.Frame(

            self.root,

            bg=CARD
        )

        frame.pack(

            fill="both",

            expand=True,

            padx=20,

            pady=10
        )

        headers = [

            "ID",
            "ACCOUNT",
            "TYPE",
            "AMOUNT",
            "DATE"
        ]

        for col, text in enumerate(headers):

            tk.Label(

                frame,

                text=text,

                bg=CARD_LIGHT,

                fg=WHITE,

                font=("Segoe UI", 8, "bold"),

                width=20,

                pady=8
            ).grid(

                row=0,

                column=col,

                padx=1
            )

        recent = transactions[::-1]

        for row, transaction in enumerate(

            recent,

            start=1
        ):

            values = [

                transaction["id"][-8:],

                transaction["account"],

                transaction["type"],

                f"৳ {transaction['amount']:,.2f}",

                transaction["date"]
            ]

            for col, value in enumerate(values):

                tk.Label(

                    frame,

                    text=value,

                    bg=CARD,

                    fg=WHITE,

                    font=("Segoe UI", 7),

                    width=20,

                    pady=7
                ).grid(

                    row=row,

                    column=col,

                    padx=1
                )

        self.admin_back()

    # ========================================================
    # BACK TO DASHBOARD
    # ========================================================

    def back_to_dashboard(self):

        tk.Button(

            self.root,

            text="←  BACK TO DASHBOARD",

            command=self.user_dashboard,

            bg=BG,

            fg=LIGHT,

            activebackground=BG,

            activeforeground=WHITE,

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2"
        ).pack(
            pady=5
        )

        self.footer()

    # ========================================================
    # ADMIN BACK
    # ========================================================

    def admin_back(self):

        tk.Button(

            self.root,

            text="←  BACK TO ADMIN PANEL",

            command=self.admin_dashboard,

            bg=BG,

            fg=LIGHT,

            activebackground=BG,

            activeforeground=WHITE,

            relief="flat",

            font=("Segoe UI", 9),

            cursor="hand2"
        ).pack(
            pady=5
        )

        self.footer()

    # ========================================================
    # LOGOUT
    # ========================================================

    def logout(self):

        global current_account

        current_account = None

        self.show_welcome()


# ============================================================
# START PROGRAM
# ============================================================

root = tk.Tk()

app = ATMApp(
    root
)

root.mainloop()
