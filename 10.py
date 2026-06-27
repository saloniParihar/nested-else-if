"""10. Military Recruitment Fitness System

Selection is based on age, BMI, running time, and medical condition.

If age is between 18 and 25, then check BMI. If BMI is between 18 and 25, then check running time. If running time is less than or equal to 15 minutes, then check medical. If medical is fit, select; otherwise medical reject. If running time is more than 15, physical fail. If BMI is not in range, BMI fail.

If age is between 26 and 30, then check running time and medical. If running time is less than or equal to 14 and medical is fit, conditional selection; otherwise reject.

If age is above 30 or below 18, not eligible.

Input:
Age = 23
BMI = 22
Running Time = 14
Medical = fit

Output:
Selection Status = Selected"""
#_______________________________
age = int(input("Enter Age: "))

if 18 <= age <= 25:
    bmi = float(input("Enter BMI: "))

    if 18 <= bmi <= 25:
        running = int(input("Enter Running Time: "))

        if running <= 15:
            medical = input("Medical Status (fit/unfit): ")

            if medical == "fit":
                print("Selection Status = Selected")
            else:
                print("Selection Status = Medical Reject")
        else:
            print("Selection Status = Physical Fail")
    else:
        print("Selection Status = BMI Fail")

elif 26 <= age <= 30:
    running = int(input("Enter Running Time: "))
    medical = input("Medical Status (fit/unfit): ")

    if running <= 14 and medical == "fit":
        print("Selection Status = Conditional Selection")
    else:
        print("Selection Status = Rejected")

else:
    print("Selection Status = Not Eligible")