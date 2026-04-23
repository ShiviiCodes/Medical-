class Patient:
    def __init__(self, name, age, disease, doctor, department):
        self.name = name
        self.age = age
        self.disease = disease
        self.doctor = doctor
        self.department = department

    def get_info(self):
        return {
            "name":       self.name,
            "age":        self.age,
            "disease":    self.disease,
            "doctor":     self.doctor,
            "department": self.department
        }

    def to_mongo(self):
        """Return a dict ready to insert into MongoDB."""
        return self.get_info()
