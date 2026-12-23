while True:
    print("\n 1.add student")
    print("\n 2.view students")
    print("\n 3.exit")

    choice=input("Enter the choice: ")

    if choice=="1":
        name=input("Enter the name: ")
        Age=int(input("Enter the age: " ))
        coures=input("Enter the coures")

        with open("student.txt","a") as file:
            file.write(f"name:{name} age:{Age} coures:{coures}\n")
        print("student details saved")

    elif choice=="2":
        try:
            with open("student.txt","r") as file:
                print("\n students records")
                print(file.read())
        except:
            print("file is not found")

    elif choice=="3":
        print("thank you!")
        break
    else:
        print("invalid file name")