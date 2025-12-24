class Employee:
    def __init__(self, emp_ID, emp_name, emp_doj, emp_desig, emp_pay_per_hr, emp_addr):
        self.emp_ID = emp_ID
        self.emp_name = emp_name
        self.emp_doj = emp_doj
        self.emp_desig = emp_desig
        self.emp_pay_per_hr = emp_pay_per_hr
        self.emp_addr = emp_addr
        file_obj = open("EmpData.txt", "w")
        file_obj.write(f"{self.emp_ID}, {self.emp_name}, {self.emp_doj}, {self.emp_desig}, {self.emp_pay_per_hr},{self.emp_addr}\n")
        file_obj.close()
        options = ["Update records in the main file", "Read records from the main file", "Search records from the file", "Exit"]
        opt1 = "1. Update records in the main file"
        opt2 = "2. Read records from the main file"
        opt3 = "3. Search records from the file"
        opt4 = "4. Exit"
        print("\n",opt1,"\n",opt2,"\n",opt3,"\n",opt4,"\n")
        selection = int(input("Select an option 1-4: "))
        if selection == 1:
            emp_ID = input("enter the employee's number: ")
            emp_name = input("enter the employee's name: ")
            emp_doj = input("enter the employee's date of joining: ")
            emp_desig = input("enter the employee's designation: ")
            emp_pay_per_hr = input("enter the employee's pay per hour: ")
            emp_addr = input("enter the employee's address: ")
            file_obj = open("EmpData.txt", "a")
            file_obj.write(f"{emp_ID},{emp_name},{emp_doj},{emp_desig},{emp_pay_per_hr},{emp_addr}\n")
            cont = input("Do you want to continue entering information? ")
        elif selection == 2:
            file_obj = open("EmpData.txt", "r")
            contents = file_obj.read()
            file_obj.close()
            print()
            print(contents)
        elif selection == 3:
            file_obj = open("EmpData.txt", "r")
            contents = file_obj.read()
            current_rec = contents.split('\n')
            print(current_rec)
            searchID = input("Enter the employee's ID number: ")
            for rec in current_rec:
                if searchID in rec:
                    print(rec)
def main():
    e = Employee(64891, "Sumedha Singh", "2/10/22", "Management Consultant", 30, "Somerset County")
main()