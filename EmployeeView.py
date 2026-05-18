#EmployeeView.py<---File Name and Module Name
import pickle
def viewemployee():
    eno=int(input("Enter Employee Number to View Details:"))
    #get all the records from file
    records=[]
    with open("alldata\\empproj.pick","rb") as fp:
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #To display emp details
    found=False
    for record in records:
        if(record[0]==eno):
            rec=record
            found=True
            break
    print("-------------------------------------------------------")
    if(found):
       print("\tEmployee Number:{}".format(rec[0]))
       print("\tEmployee Name:{}".format(rec[1]))
       print("\tEmployee Salary:{}".format(rec[2]))
       print("\tEmployee Comp Name:{}".format(rec[3]))
    else:
        print("\tEmployee Number {} Does not Exist".format(eno))
    print("-------------------------------------------------------")


def viewallemployees():
    with open("alldata\\empproj.pick","rb") as fp:
        print("-----------------------------------------------------")
        print("\tENO\tNAME\tSAL\t\tCOMP NAME")
        print("-----------------------------------------------------")
        while(True):
            try:
               record = pickle.load(fp)
               for val in record:
                   print("\t{}".format(val),end="  ")
               print()
            except EOFError:
                print("-----------------------------------------------------")
                break
