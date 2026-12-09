class Patient:
    def __init__(self, name, bill_amount):
        self.name = name
        self.bill_amount = bill_amount
        display_patient_info(self)
        
        def get_info(self):
        return f"Name: {self.name}, Bill Amount: ${self.bill_amount:.2f}"

class SeniorPatient(Patient):
    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount)
        self.discount_rate = 0.20  # 20% discount for senior patients

    def get_info(self):
        discounted_amount = self.bill_amount * (1 - self.discount_rate)
        return f"Name: {self.name}, Original Bill Amount: {self.bill_amount:.2f}, Discounted Bill Amount: {discounted_amount:.2f}"

class PhilHealthPatient(Patient):
    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount)
        self.discount_rate = 0.15  # 15% discount for PhilHealth patients

    def get_info(self):
        discounted_amount = self.bill_amount * (1 - self.discount_rate)
        return f"Name: {self.name}, Original Bill Amount: {self.bill_amount:.2f}, Discounted Bill Amount: {discounted_amount:.2f}"

    