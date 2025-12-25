class BeautySalon:
    _instance = None

    def __new__(cls, name):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.name = name
            cls._instance.clients = []
            cls._instance.masters = []
            cls._instance.appointments = []
            cls._instance.products = []
            cls._instance.reviews = []
            cls._instance.product_sales = []
            cls._instance.income_cash = 0.0
            cls._instance.income_bonus = 0.0
        return cls._instance

    # ===== Додавання об’єктів =====
    def add_client(self, client):
        self.clients.append(client)

    def add_master(self, master):
        self.masters.append(master)

    def create_appointment(self, appointment, cash_paid, bonus_used):
        self.appointments.append(appointment)
        self.income_cash += cash_paid
        self.income_bonus += bonus_used

    def add_product(self, product):
        self.products.append(product)

    def add_review(self, review):
        self.reviews.append(review)

    def add_product_sale(self, sale):
        self.product_sales.append(sale)
