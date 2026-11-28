from src.ui.interface import Interface

def main():
    app = Interface()
    app.show_menu()
    app.root.mainloop()

if __name__ == "__main__":
    main()
