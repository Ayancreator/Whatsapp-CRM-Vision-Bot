import customtkinter as ctk
global contact
contact = ""
def Gui():
    def save_contact():
        global contact
        contact = entry.get().strip()
        if contact:
            print(f"📌 Selected contact: {contact}")  # Use for auto-reply
            root.destroy()
        else:
            status_label.configure(text="⚠ Please enter a name", text_color="red")
    def check_unread():
        global contact
        contact = '$checkunread$'
        root.destroy()
    # Setup CustomTkinter
    ctk.set_appearance_mode("dark")  # or "light"
    ctk.set_default_color_theme("green")  # matches parrot green preference

    # Create main window
    root = ctk.CTk()
    root.title("WhatsApp Auto Reply")
    root.geometry("300x300")
    root.resizable(False, False)

    # Widgets
    label = ctk.CTkLabel(root, text="Enter Contact Name:", text_color="lime")
    label.pack(pady=(15, 5))

    entry = ctk.CTkEntry(root, placeholder_text="Type here...", width=220)
    entry.pack(pady=5)
    entry.focus()

    btn = ctk.CTkButton(root, text="✅ OK", width=100, command=save_contact)
    btn.pack(pady=10)
    btn1 = ctk.CTkButton(root, text="Reply Unread", width=100, command=check_unread,fg_color='blue')
    btn1.pack(pady=10)

    status_label = ctk.CTkLabel(root, text="")
    status_label.pack()

    # Run app
    root.mainloop()
    return contact
