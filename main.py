import tkinter as tk

class FlowerShopApp:
    def __init__(self, root):
        self.root = root

        self.root.title("Цветочный магазин")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.create_interface()

    def create_interface(self):

        # ===== Левая панель =====

        menu_frame = tk.Frame(
            self.root,
            bg="#f8d7e3",
            width=230
        )

        menu_frame.pack(
            side="left",
            fill="y"
        )

        menu_frame.pack_propagate(False)

        # Название магазина
        title = tk.Label(
            menu_frame,
            text="🌷\nЦВЕТОЧНЫЙ\nМАГАЗИН",
            bg="#f8d7e3",
            fg="#5a3040",
            font=("Arial", 18, "bold")
        )

        title.pack(
            pady=30
        )

        # ===== Кнопки меню =====

        buttons = [
            ("🏠  Главная", self.show_home),
            ("🌹  Товары", self.show_products),
            ("👤  Клиенты", self.show_clients),
            ("🛒  Заказы", self.show_orders),
            ("🚚  Поставщики", self.show_suppliers),
            ("👨‍💼  Сотрудники", self.show_employees),
            ("🔍  Поиск", self.show_search),
            ("📊  Отчёты", self.show_reports)
        ]

        for text, command in buttons:

            button = tk.Button(
                menu_frame,
                text=text,
                command=command,
                bg="#ffffff",
                fg="#4a2834",
                font=("Arial", 11),
                relief="flat",
                anchor="w",
                padx=20,
                cursor="hand2"
            )

            button.pack(
                fill="x",
                padx=15,
                pady=4,
                ipady=8
            )

        # ===== Кнопка выхода =====

        exit_button = tk.Button(
            menu_frame,
            text="🚪  Выход",
            command=self.root.destroy,
            bg="#ffffff",
            fg="#8b0000",
            font=("Arial", 11),
            relief="flat",
            anchor="w",
            padx=20,
            cursor="hand2"
        )

        exit_button.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20,
            ipady=8
        )

        # ===== Правая часть =====

        self.content_frame = tk.Frame(
            self.root,
            bg="#fff9fb"
        )

        self.content_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.show_home()

    # ==========================================
    # ГЛАВНАЯ
    # ==========================================

    def show_home(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="Добро пожаловать! 🌷",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 28, "bold")
        )

        title.pack(
            pady=(80, 10)
        )

        subtitle = tk.Label(
            self.content_frame,
            text="Информационная система\n"
                 "управления цветочным магазином",
            bg="#fff9fb",
            fg="#555555",
            font=("Arial", 16)
        )

        subtitle.pack(
            pady=10
        )

        info = tk.Label(
            self.content_frame,
            text="Выберите раздел в меню слева",
            bg="#fff9fb",
            fg="#777777",
            font=("Arial", 12)
        )

        info.pack(
            pady=20
        )

    # ==========================================
    # ТОВАРЫ
    # ==========================================

    def show_products(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="🌹 Товары",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет каталог цветов и товаров.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # КЛИЕНТЫ
    # ==========================================

    def show_clients(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="👤 Клиенты",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет база клиентов.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # ЗАКАЗЫ
    # ==========================================

    def show_orders(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="🛒 Заказы",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет управление заказами.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # ПОСТАВЩИКИ
    # ==========================================

    def show_suppliers(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="🚚 Поставщики",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет база поставщиков.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # СОТРУДНИКИ
    # ==========================================

    def show_employees(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="👨‍💼 Сотрудники",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет база сотрудников.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # ПОИСК
    # ==========================================

    def show_search(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="🔍 Поиск",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет расширенный поиск.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # ОТЧЁТЫ
    # ==========================================

    def show_reports(self):

        self.clear_content()

        title = tk.Label(
            self.content_frame,
            text="📊 Отчёты",
            bg="#fff9fb",
            fg="#5a3040",
            font=("Arial", 24, "bold")
        )

        title.pack(
            pady=30
        )

        message = tk.Label(
            self.content_frame,
            text="Здесь будет экспорт данных в Word и Excel.",
            bg="#fff9fb",
            font=("Arial", 14)
        )

        message.pack()

    # ==========================================
    # ОЧИСТКА ПРАВОЙ ЧАСТИ
    # ==========================================

    def clear_content(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()


# ==============================================
# ЗАПУСК ПРОГРАММЫ
# ==============================================

if __name__ == "__main__":
    root = tk.Tk()

    app = FlowerShopApp(root)

    root.mainloop()
