class Patient:
    def __init__(self, id=None, name=None, last_name=None, mrn=None, date_of_birth=None,
                 blood_group=None, phone_number=None):
        self.id = id
        self.name = name
        self.last_name = last_name
        self.mrn = mrn
        self.date_of_birth = date_of_birth
        self.blood_group = blood_group
        self.phone_number = phone_number

    def __str__(self):
        return (f'Id:{self.id}, Name:{self.name}, Last Name:{self.last_name}, '
                f'MRN:{self.mrn}, Date of Birth:{self.date_of_birth}, '
                f'Blood Of Group:{self.blood_group}, Phone Number:{self.phone_number}')

