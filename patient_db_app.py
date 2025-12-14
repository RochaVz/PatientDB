from patient import Patient
from patient_dao import PatientDAO

print('*** Patients db ***')
option = None
while option != 5:
    print(f'''patient registration:
    1.Select Patient
    2.Insert Patient
    3.Update Patient
    4.Delete Patient
    5.Exit  ''')
    option = int(input('Enter your choice: '))
    if option == 1:
        patients = PatientDAO.select()
        print('\n*** Patient list ***')
        for patient in patients:
            print(patient)
    elif option == 2:
        name_var = input('Enter Patient Name: ')
        last_name_var = input('Enter last name: ')
        mrn_var = input('Enter MRN: ')
        date_of_birth_var = input('Enter date of birth: ')
        blood_group_var = input('Enter blood group: ')
        phone_number_var = input('Enter phone number: ')

        patient = Patient(name=name_var, last_name=last_name_var,mrn=mrn_var,
                          date_of_birth=date_of_birth_var,blood_group=blood_group_var,
                          phone_number=phone_number_var)
        inserted_patients= PatientDAO.insert(patient)
        print(f'Inserted Patient: {inserted_patients}')
    elif option == 3:
        id_patient_var = int(input('Enter Patient ID to update: '))
        name_var = input('Enter patient name: ')
        last_name_var = input('Enter last name: ')
        mrn_var = input('Enter mrn value: ')
        date_of_birth_var = input('Enter date of birth: ')
        blood_group_var = input('Enter blood group: ')
        phone_number_var = input('Enter phone number: ')
        patient = Patient(id_patient_var, name_var, last_name_var, mrn_var,
                          date_of_birth_var,blood_group_var,phone_number_var)
        updated_patients = PatientDAO.update(patient)
        print(f'Updated Patient: {updated_patients}')
    elif option == 4:
        id_patient_var = int(input('Enter Patient ID to delete: '))
        patient = Patient(id=id_patient_var)
        deleted_patients = PatientDAO.delete(patient)
        print(f'Deleted Patient: {deleted_patients}')
else:
    print('Logout app')

