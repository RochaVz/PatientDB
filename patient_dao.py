from connection import Connection
from patient import Patient

class PatientDAO:
    SELECT = 'SELECT * FROM patient ORDER BY id'
    INSERT = ('INSERT INTO patient (name, `last name`, mrn, date_of_birth, blood_group, phone_number) '
              'VALUES (%s, %s, %s, %s, %s, %s)')
    UPDATE = ('UPDATE patient SET name=%s, `last name`=%s, mrn=%s, date_of_birth=%s, blood_group=%s, '
              'phone_number=%s WHERE id=%s')
    DELETE = 'DELETE FROM patient WHERE id=%s'

    @classmethod
    def select(cls):
        connection = None
        try:
            connection = Connection.obtain_connection()
            cursor = connection.cursor()
            cursor.execute(cls.SELECT)
            records = cursor.fetchall()
            # table class mapping
            patients = []
            for record in records:
                patient = Patient(record[0], record[1],
                                  record[2], record[3],
                                  record[4], record[5],
                                  record[6]
                                  )
                patients.append(patient)
            return patients

        except Exception as e:
            print(f'An error occurred while selecting patient: {e}')
        finally:
            if connection is not None:
                cursor.close()
                Connection.delivery_connection(connection)

    @classmethod
    def insert(cls, patient):
        connection = None
        try:
            connection = Connection.obtain_connection()
            cursor = connection.cursor()
            values = (patient.name, patient.last_name, patient.mrn, patient.date_of_birth,
                      patient.blood_group, patient.phone_number)
            cursor.execute(cls.INSERT, values)
            connection.commit()
            return cursor.rowcount

        except Exception as e:
            print(f'An error occurred while inserting patient: {e}')
        finally:
            if connection is not None:
                cursor.close()
                Connection.delivery_connection(connection)

    @classmethod
    def update(cls, patient):
        connection = None
        try:
            connection = Connection.obtain_connection()
            cursor = connection.cursor()
            values = (patient.name, patient.last_name, patient.mrn, patient.date_of_birth,
                      patient.blood_group, patient.phone_number, patient.id)
            cursor.execute(cls.UPDATE, values)
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            print(f'An error occurred while updating patient: {e}')
        finally:
            if connection is not None:
                cursor.close()
                Connection.delivery_connection(connection)

    @classmethod
    def delete(cls, patient):
        connection = None
        try:
            connection = Connection.obtain_connection()
            cursor = connection.cursor()
            values = (patient.id, )
            cursor.execute(cls.DELETE, values)
            connection.commit()
            return cursor.rowcount
        except Exception as e:
            print(f'An error occurred while deleting patient: {e}')
            connection.close()
            Connection.delivery_connection(connection)

if __name__ == '__main__':
    # patient1 = Patient(name='Alejandra', last_name='Tellez', mrn='34567',
    # date_of_birth='1998-07-30',blood_group='A-', phone_number='3471053798')
    # updated_patients = PatientDAO.insert(patient1)
    # print(f'updated_patients: {updated_patients}')

    # update_patient = Patient(4, 'Alexa', 'Telles',34567,
    #                          date_of_birth='2021-05-01', blood_group='O+', phone_number='+9112345678' )
    # updated_patients = PatientDAO.update(update_patient)
    # print(f'updated_patients: {updated_patients}')

    delete_patient = Patient(id=4)
    deleted_patients = PatientDAO.delete(delete_patient)
    print(f'Deleted patients: {deleted_patients}')

    patients = PatientDAO.select()
    for patient in patients:
        print(patient)
