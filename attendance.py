import sys
def check_attendance(classes_held, classes_attended):
    return (classes_attended/classes_held)*100

if __name__ == "__main__":
    try:
        #cli 
        if len(sys.argv) == 3:
           classes_held = int(sys.argv[1])
           classes_attended = int(sys.argv[2])
        else:
             classes_held = int(input("enter the number of classes held:"))
             classes_attended = int(input("enter the number of classes attended:"))
             
        result = check_attendance(classes_held, classes_attended)
        if result >= 75:
           print(f" Attendence percentage is : {result}")
           print("student is eligible ")
        else: 
             print(f" Attendence percentage is : {result}")
             print("student is not eligible ")
        
    except ValueError:
           print("inavlid input, please enter the correct input")         
                       
             
                 
           