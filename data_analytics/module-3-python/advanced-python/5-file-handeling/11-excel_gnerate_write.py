file=open("students_data.xlsx","w")
if file.mode=='w':
    file.write("id Name  Age Salary\n")
    file.write("1001  Brijesh 35 11500\n")
    file.write("1002 Noorie 24  35000\n")
    file.write("1003 Vaidehi 25 36000\n")