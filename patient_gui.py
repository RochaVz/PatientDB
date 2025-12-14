import tkinter
from tkinter import ttk
from tkinter.messagebox import showerror, showinfo
import tk
from patient import Patient
from patient_dao import PatientDAO

class App(tkinter.Tk):
    WINDOW_COLOR = '#1d2d44'
    def __init__(self):
        super().__init__()
        self.id_patient = None
        self.window_config()
        self.grid_config()
        self.show_title()
        self.show_form()
        self.load_table()
        self.show_buttons()

    def window_config(self):
        self.title('Patient db')
        self.geometry('700x500')
        self.configure(bg=App.WINDOW_COLOR)
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure(self, background=App.WINDOW_COLOR,
                             foreground='white',
                             fieldbackground='black',)

    def grid_config(self):
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

    def show_title(self):
        label = ttk.Label(self, text='Patient DB',
                          font=('Arial', 15, 'bold'),
                          background=App.WINDOW_COLOR,
                          foreground='white')
        label.grid(row=0, column=0, columnspan=2, pady=30)

    def show_form(self):
        self.frame_form = ttk.Frame()
        # Name
        name_l = ttk.Label(self.frame_form, text='Name: ')
        name_l.grid(row=0, column=0, sticky= 'w', pady=10, padx=5)
        self.name_t = ttk.Entry(self.frame_form)
        self.name_t.grid(row=0, column=1)
        # Last name
        last_name_l = ttk.Label(self.frame_form, text='Last Name: ')
        last_name_l.grid(row=1, column=0, sticky='w', pady=10, padx=5)
        self.last_name_t = ttk.Entry(self.frame_form)
        self.last_name_t.grid(row=1, column=1)
        # Mrn
        mrn_l = ttk.Label(self.frame_form, text='MRN: ')
        mrn_l.grid(row=2, column=0, sticky='w', pady=10, padx=5)
        self.mrn_t = ttk.Entry(self.frame_form)
        self.mrn_t.grid(row=2, column=1)
        # Date of birth
        date_of_birth_l = ttk.Label(self.frame_form, text='Date of Birth: ')
        date_of_birth_l.grid(row=3, column=0, sticky='w', pady=10, padx=5)
        self.date_of_birth_t = ttk.Entry(self.frame_form)
        self.date_of_birth_t.grid(row=3, column=1)
        # Blood group
        blood_group_l = ttk.Label(self.frame_form, text='Blood Group: ')
        blood_group_l.grid(row=4, column=0, sticky='w', pady=10, padx=5)
        self.blood_group_t = ttk.Entry(self.frame_form)
        self.blood_group_t.grid(row=4, column=1)
        # phone number
        phone_number_l = ttk.Label(self.frame_form, text='Phone Number: ')
        phone_number_l.grid(row=5, column=0, sticky='w', pady=10, padx=5)
        self.phone_number_t = ttk.Entry(self.frame_form)
        self.phone_number_t.grid(row=5, column=1)

        # publish frame_form
        self.frame_form.grid(row=1, column=0)

    def load_table(self):
        # create an a frame to show table
        self.frame_table = ttk.Frame(self)
        self.style.configure('Treeview', background='black',
                             foreground='white',
                             fieldbackground='black',
                             rowheight=20)
        columns = ('Id','Name', 'Last Name', 'Mrn',
                   'Date of Birth','Blood Group','Phone Number')
        self.table = ttk.Treeview(self.frame_table, columns=columns, show='headings',)

        self.table.heading('Id', text='Id', anchor='center')
        self.table.heading('Name', text='Name', anchor='w')
        self.table.heading('Last Name', text='Last Name', anchor='w')
        self.table.heading('Mrn', text='Mrn', anchor='w')
        self.table.heading('Date of Birth',text='Date of Birth', anchor='w' )
        self.table.heading('Blood Group', text='Blood Group', anchor='w')
        self.table.heading('Phone Number', text='Phone Number', anchor='w')

        self.table.column('Id', anchor='center', width=30)
        self.table.column('Name', anchor='w', width=80)
        self.table.column('Last Name', anchor='w', width=80)
        self.table.column('Mrn', anchor='w', width=40)
        self.table.column('Date of Birth', anchor='w', width=80)
        self.table.column('Blood Group', anchor='w', width=40)
        self.table.column('Phone Number', anchor='w', width=100)

        patients = PatientDAO.select()
        for patient in patients:
            self.table.insert(parent='',index='end',
                              values=(patient.id, patient.name, patient.last_name,
                                      patient.mrn, patient.date_of_birth, patient.blood_group,
                                      patient.phone_number))
        scrollbar = ttk.Scrollbar(self.frame_table, orient='vertical',
                                  command=self.table.yview)
        self.table.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns')

        # asociate event select
        self.table.bind('<<TreeviewSelect>>', self.load_patient)

        # publish table
        self.table.grid(row=0, column=0)
        self.frame_table.grid(row=1, column=1, padx=20)

    def show_buttons(self):
        self.frame_buttons = ttk.Frame()
        # add button
        add_button = ttk.Button(self.frame_buttons, text='Save',
                                command=self.validate_patient)
        add_button.grid(row=0, column=0, padx=30)
        # delete button
        delete_button = ttk.Button(self.frame_buttons, text='Delete',
                                   command=self.delete_patient)
        delete_button.grid(row=0, column=1, padx=30)
        # clear button
        clear_button = ttk.Button(self.frame_buttons, text='Clear',
                                  command=self.clear_data)
        clear_button.grid(row=0, column=2, padx=30)

        self.frame_buttons.grid(row=2, column=0, columnspan=2, pady=20)

        self.style.configure('TButton', background='#005f73')
        self.style.map('TButton', background=[('active','#0a9396')])

    def validate_patient(self):
        if(self.name_t.get() and self.last_name_t.get() and self.mrn_t.get()):
            if self.validate_mrn():
                self.save_patient()
            else:
                showerror(title='Caution', message='Value MRN does not numeric')
                self.mrn_t.delete(0, 'end')
                self.mrn_t.focus_set()
        else:
            showerror(title='Caution', message='Please fill all fields')
            self.name_t.focus_set()

    def validate_mrn(self):
        try:
            int(self.mrn_t.get())
            return True
        except:
            return False

    def save_patient(self):
        # retrieve the values from the text boxes
        name = self.name_t.get()
        last_name = self.last_name_t.get()
        mrn = self.mrn_t.get()
        date_of_birth = self.date_of_birth_t.get()
        blood_group = self.blood_group_t.get()
        phone_number = self.phone_number_t.get()
        # validate value of self.id_patient
        if self.id_patient is None:
            patient = Patient(name=name, last_name=last_name, mrn=mrn,
                              date_of_birth=date_of_birth, blood_group=blood_group,
                              phone_number=phone_number)
            PatientDAO.insert(patient)
            showinfo(title='Add', message='Patient added...')
        else:
            patient = Patient(self.id_patient, name, last_name, mrn,
                              date_of_birth, blood_group, phone_number)
            PatientDAO.update(patient)
            showinfo(title='Update', message='Patient updated...')
        # we show the data again and clear form
        self.reload_data()

    def load_patient(self, event):
        selected_element = self.table.selection()[0]
        element = self.table.item(selected_element)
        patient_t = element['values']
        # recovery every value of the patient
        self.id_patient = patient_t[0]
        name = patient_t[1]
        last_name = patient_t[2]
        mrn = patient_t[3]
        date_of_birth = patient_t[4]
        blood_group = patient_t[5]
        phone_number = patient_t[6]
        # before load, clear form
        self.clear_form()
        # load values in form
        self.name_t.insert(0, name)
        self.last_name_t.insert(0, last_name)
        self.mrn_t.insert(0, mrn)
        self.date_of_birth_t.insert(0, date_of_birth)
        self.blood_group_t.insert(0, blood_group)
        self.phone_number_t.insert(0, phone_number)

    def reload_data(self):
        self.load_table()
        # clear data
        self.clear_data()

    def delete_patient(self):
        if self.id_patient is None:
            showerror(title='Caution', message='You must select the patient to delete')
        else:
            patient = Patient(self.id_patient)
            PatientDAO.delete(patient)
            showinfo(title='Delete', message='Patient deleted...')
            self.reload_data()

    def clear_data(self):
        self.clear_form()

    def clear_form(self):
        self.name_t.delete(0, 'end')
        self.last_name_t.delete(0, 'end')
        self.mrn_t.delete(0, 'end')
        self.date_of_birth_t.delete(0, 'end')
        self.blood_group_t.delete(0, 'end')
        self.phone_number_t.delete(0, 'end')

if __name__ == '__main__':
    app = App()
    app.mainloop()
