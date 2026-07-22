import csv
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt



CSV_FILE = r"C:\Users\admin\Desktop\Desktop 23-05-2026\project12\students.csv"



class Student:


    def __init__(self, roll, name, age, course, python, sql, html):

        self.roll = roll
        self.name = name
        self.age = age
        self.course = course
        self.python = python
        self.sql = sql
        self.html = html



    def total(self):

        return self.python + self.sql + self.html



    def percentage(self):

        return self.total() / 3



    def grade(self):

        p = self.percentage()


        if p >= 90:
            return "A+"

        elif p >= 80:
            return "A"

        elif p >= 70:
            return "B"

        elif p >= 60:
            return "C"

        elif p >= 35:
            return "D"

        else:
            return "FAIL"



    def result(self):

        if self.python >= 35 and self.sql >= 35 and self.html >= 35:

            return "PASS"

        return "FAIL"




students = []



# ================= LOAD CSV =================


def load_students():


    students.clear()


    if not os.path.exists(CSV_FILE):

        print("CSV File Not Found")

        return



    with open(CSV_FILE,"r") as file:


        reader = csv.reader(file)

        next(reader)



        for row in reader:


            students.append(

                Student(

                    int(row[0]),
                    row[1],
                    int(row[2]),
                    row[3],
                    int(row[4]),
                    int(row[5]),
                    int(row[6])

                )

            )


    print("CSV Loaded Successfully")





# ================= SAVE CSV =================


def save_students():


    with open(CSV_FILE,"w",newline="") as file:


        writer = csv.writer(file)



        writer.writerow(

            [
                "RollNo",
                "Name",
                "Age",
                "Course",
                "Python",
                "SQL",
                "HTML_CSS"
            ]

        )



        for s in students:


            writer.writerow(

                [

                    s.roll,
                    s.name,
                    s.age,
                    s.course,
                    s.python,
                    s.sql,
                    s.html

                ]

            )


    print("CSV Saved Successfully")







# ================= ADD STUDENT =================


def add_student():


    roll=int(input("Roll No : "))

    name=input("Name : ")

    age=int(input("Age : "))

    course=input("Course : ")

    python=int(input("Python : "))

    sql=int(input("SQL : "))

    html=int(input("HTML/CSS : "))



    students.append(

        Student(

            roll,
            name,
            age,
            course,
            python,
            sql,
            html

        )

    )


    print("Student Added")







# ================= VIEW =================


def view_students():


    if len(students)==0:

        print("No Records")

        return



    for s in students:


        print("-------------------------")

        print("Roll :",s.roll)

        print("Name :",s.name)

        print("Age :",s.age)

        print("Course :",s.course)

        print("Python :",s.python)

        print("SQL :",s.sql)

        print("HTML :",s.html)

        print("Total :",s.total())

        print("Percentage :",round(s.percentage(),2))

        print("Grade :",s.grade())

        print("Result :",s.result())







# ================= SEARCH =================


def search_student():


    roll=int(input("Enter Roll No : "))



    for s in students:


        if s.roll == roll:


            print("Name :",s.name)

            print("Percentage :",s.percentage())

            print("Grade :",s.grade())

            return



    print("Record Not Found")








# ================= TOPPER =================


def topper():


    top=max(

        students,

        key=lambda x:x.total()

    )


    print("\nTOPPER")

    print("Name :",top.name)

    print("Total :",top.total())

    print("Percentage :",top.percentage())







# ================= PANDAS =================


def pandas_analysis():


    data=[]


    for s in students:


        data.append(

            {

            "RollNo":s.roll,

            "Name":s.name,

            "Python":s.python,

            "SQL":s.sql,

            "HTML_CSS":s.html,

            "Total":s.total(),

            "Percentage":s.percentage(),

            "Grade":s.grade(),

            "Result":s.result()

            }

        )



    df=pd.DataFrame(data)



    pd.set_option("display.max_columns",None)

    pd.set_option("display.width",1000)



    print("\nPandas Data")

    print(df.to_string(index=False))



    df.to_csv(

        "students_result.csv",

        index=False

    )



    marks=np.array(df["Percentage"])



    print("\nNumPy Statistics")

    print("Average :",np.mean(marks))

    print("Highest :",np.max(marks))

    print("Lowest :",np.min(marks))






# ================= MATPLOTLIB =================


def matplotlib_chart():


    name=[]

    marks=[]



    for s in students:


        name.append(s.name)

        marks.append(s.percentage())





    # BAR CHART


    plt.figure(figsize=(10,5))


    plt.bar(

        name,

        marks

    )


    plt.xlabel("Student Name")

    plt.ylabel("Percentage")

    plt.title("Student Result Bar Chart")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()





    # PIE CHART


    plt.figure(figsize=(8,8))


    plt.pie(

        marks,

        labels=name,

        autopct="%1.1f%%"

    )


    plt.title("Student Result Pie Chart")

    plt.show()





    # LINE CHART


    plt.figure(figsize=(10,5))


    plt.plot(

        name,

        marks,

        marker="o"

    )


    plt.xlabel("Student Name")

    plt.ylabel("Percentage")

    plt.title("Student Performance Line Chart")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()







# ================= MENU =================



load_students()



while True:


    print("""
1 Add Student
2 View Student
3 Search Student
4 Topper
5 Pandas + NumPy
6 Matplotlib Chart
7 Save CSV
8 Exit
""")


    choice=int(input("Enter Choice : "))



    if choice==1:

        add_student()



    elif choice==2:

        view_students()



    elif choice==3:

        search_student()



    elif choice==4:

        topper()



    elif choice==5:

        pandas_analysis()



    elif choice==6:

        matplotlib_chart()



    elif choice==7:

        save_students()



    elif choice==8:


        save_students()

        break
