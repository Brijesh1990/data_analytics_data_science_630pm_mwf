# append are add something inside of file 
# append can not removed content from file 
# if file does not exist create a new file 

with open("list.txt","a+") as file:
    if file.mode=="a+":
        txt="\n but i am doing external"
        print(file.write(txt))
        print(file.seek(0))
        print(file.read())
        
        