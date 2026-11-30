# CIS 1051 Final Project
# Student Task Tracker

# Store assignment information in separate lists
task_names = [] # task_names = ["Python Homework", "Math Assignment"]
task_deadlines = [] # task_deadlines = ["2026-12-05", "2026-12-12"] 
task_status = [] # task_status = ["No", "Yes"]
# 여기서 No는 미완료, Yes는 완료를 의미한다.
# task_names[0]은 첫 번째 과제 이름이고,
# task_deadlines[0]은 그 과제의 마감일이다.
################################################################
# Function 1: Add a new assignment
def add_task():

    print("\n--- Add New Assignment ---")

    name = input("Enter assignment name: ")
    # Enter assignment name: Python Homework (예시) 
    deadline = input("Enter deadline (YYYY-MM-DD): ")
    # Enter deadline (YYYY-MM-DD): 2026-12-05 (예시) 
    # append()는 list에 새로운 데이터를 추가하는 기능 
    task_names.append(name)
    task_deadlines.append(deadline)
    task_status.append("No") # No는 과제 미완료를 의미  

    print("Assignment added successfully!")
################################################################
# Function 2: View all assignments
def view_tasks():

    print("\n--- All Assignments ---")

    if len(task_names) == 0: # len(): list에 element가 몇 개 있는지 확인 

        print("There are no assignments yet.")
        # 과제가 하나도 없다 (len = 0) 

    else: # 과제가 최소한 1개 이상인 경우 

        for i in range(len(task_names)): # i는 무조건 0부터 시작
            # 과제가 3개라면: i는 0, 1, 2 

            print("\nAssignment Number:", i + 1)
            print("Name:", task_names[i])
            print("Deadline:", task_deadlines[i])
            print("Completed:", task_status[i])

##################################################################
# Function 3: Mark an assignment as completed
# 사용자가 선택한 과제를 완료 상태로 바꾸는 기능 
def complete_task():

    print("\n--- Mark Assignment as Completed ---")

    if len(task_names) == 0: # 과제가 있는지 확인 

        print("There are no assignments to update.")

    else:

        for i in range(len(task_names)):

            print("\nAssignment Number:", i + 1)
            print("Name:", task_names[i])
            print("Deadline:", task_deadlines[i])
            print("Completed:", task_status[i])

        number = int(input("\nEnter assignment number: "))
        # 1번 과제(0), 2번 과제(1), 3번 과제(2), ... 

        if number >= 1 and number <= len(task_names):

            task_status[number - 1] = "Yes" # number가 애초에 i+1 이었기에.
            # 리스트 인덱스는 0부터 시작하므로 1을 뺀다.
            # 편의상 i 에다가 1을 더했던거.
            # 즉, number가 1이면 실제 인덱스는 0 = number - 1 

            print("Assignment marked as completed!")

        else: # 과제 넘버가 부정확한 경우 

            print("Invalid assignment number.")

###################################################################
# Function 4: View incomplete assignments
def view_incomplete(): # 이 함수는 아직 완료되지 않은 과제를 보여줍니다.  

    print("\n--- Incomplete Assignments ---")

    count = 0 # count 값을 초기화 

    for i in range(len(task_names)):

        if task_status[i] == "No":

            print("\nName:", task_names[i])
            print("Deadline:", task_deadlines[i])

            count = count + 1 # 상태가 여전히 No 인 과제 개수를 구하는 과정
            # 미완료 과제가 3개라면 최종적으로 count는 3이 됩니다. 

    if count == 0: # 모든 과제의 상태가 Yes 라는 의미 (Yes는 과제 완료)  

        print("There are no incomplete assignments.")

###################################################################
# Function 5: View completed assignments
def view_completed(): # 이 함수는 완료된 과제를 보여줍니다.   

    print("\n--- Completed Assignments ---")

    count = 0 # count 값을 초기화 

    for i in range(len(task_names)):

        if task_status[i] == "Yes": # 지금 확인하고 있는 과제의 완료 상태가 "Yes"(완료)라면 해당 과제를 출력 

            print("\nName:", task_names[i])
            print("Deadline:", task_deadlines[i])

            count = count + 1 # 상태가 Yes 인 과제 개수를 구하는 과정
            # 완료 과제가 3개라면 최종적으로 count는 3이 됩니다.

    if count == 0: # 모든 과제의 상태가 No 라는 의미 (No는 과제 미완료) 

        print("There are no completed assignments.")


# Function 6: Display assignment summary
def show_summary():

    print("\n--- Assignment Summary ---")

    total = len(task_names) # total은 과제 이름이 저장된 list의 길이   
    completed = 0
    incomplete = 0

    for i in range(len(task_names)):

        if task_status[i] == "Yes": # 과제 상태가 'Yes'(완료) 라면 

            completed = completed + 1 # 완료 과제 개수 카운팅 

        else: # 과제 상태가 'Yes'(완료)가 아니라면 

            incomplete = incomplete + 1 # 미완료 과제 개수 카운팅 

    print("Total Assignments:", total)
    print("Completed Assignments:", completed)
    print("Incomplete Assignments:", incomplete)


# Function 7: Save assignments to a file
def save_tasks(): # 과제 정보를 텍스트 파일에 저장 

    file = open("assignments.txt", "w") # "w" 모드로 파일을 열면 기존 내용이 지워지고 새 내용으로 다시 작성된다 

    for i in range(len(task_names)): # 과제 개수만큼 반복하면서 모든 과제 정보를 파일에 저장
        # write()는 파일에 글자를 기록하는 기능 
        file.write(
            task_names[i] + "|" +
            task_deadlines[i] + "|" +
            task_status[i] + "\n"
        ) # \n은 줄바꿈 기호, \n은 다음(next) 과제를 새로운 줄에 저장하기 위한 것  

    file.close() # 파일을 닫습니다. 

    print("Assignments saved successfully!") # 사용자에게 저장이 완료되었다는 사실을 알려줍니다. 


# Function 8: Load previously saved assignments
# 이 함수는 이전에 파일에 저장했던 과제 정보를 다시 불러오는 기능 
def load_tasks():

    file = open("assignments.txt", "r")

    for line in file:

        information = line.strip().split("|") # line에 들어있는 내용을 | 를 기준으로 나눈 다음 list로 만들기
        # strip()은 문자열 양쪽 끝의 불필요한 공백이나 줄바꿈 문자를 제거
        # information은 하나의 list 형태 

        if len(information) == 3: # 과제 이름, 날짜, 완료/미완료 상태 (총 3개의 정보들) 

            task_names.append(information[0]) # list의 맨 첫번째 element 
            task_deadlines.append(information[1]) # list의 두번째 element 
            task_status.append(information[2]) # list의 세번째 element
            # append는 . 기준으로 왼쪽에 있는 list에 ( )안에 들어있는 정보(내용)를 기입해준다(넣어준다,추가한다)  

    file.close() # 파일을 닫습니다. 

    print("Previous assignments loaded successfully!") # 이전에 저장된 과제 정보를 성공적으로 불러왔다는 메시지 


# Main Program

load_tasks() # 이전에 저장했던 과제 정보를 불러옵니다.

choice = "" # 이 변수에는 사용자가 선택한 메뉴 번호가 저장됩니다.
# 예를 들어 사용자가 3번을 선택하면 다음과 같이 됩니다. choice = "3" 

while choice != "8": # 사용자가 8을 선택하지 않는 동안 계속 반복해라. !=는 '같지 않다'라는 의미 

    print("\n==============================")
    print("      STUDENT TASK TRACKER")
    print("==============================")

    print("1. Add New Assignment")
    print("2. View All Assignments")
    print("3. Mark Assignment as Completed")
    print("4. View Incomplete Assignments")
    print("5. View Completed Assignments")
    print("6. View Assignment Summary")
    print("7. Save Assignments")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ") # 1부터 8까지의 숫자들 중 하나를 골라라 


    if choice == "1": # 사용자가 1번을 선택했다면
        # 두 가지 함수가 순서대로 실행됩니다.
        add_task() # 새로운 과제를 추가
        save_tasks() # 파일에 저장


    elif choice == "2": # 사용자가 2번을 선택했다면 

        view_tasks() # 전체 과제 목록을 보여줍니다. 


    elif choice == "3": # 사용자가 3번을 선택했다면 

        complete_task() # 먼저 과제를 완료 처리하고
        save_tasks() # 파일에 저장
        # 예를 들어 "No"였던 상태가 "Yes"로 바뀌었다면 그 변경 사항을 파일에도 반영 

    elif choice == "4": # 사용자가 4번을 선택했다면 

        view_incomplete() # 미완료 과제만 보여줍니다. 


    elif choice == "5": # 사용자가 5번을 선택했다면 

        view_completed() # 완료된 과제만 보여줍니다. 


    elif choice == "6": # 사용자가 6번을 선택했다면 

        show_summary() # 전체 과제, 완료 과제, 미완료 과제의 개수를 보여줍니다. 


    elif choice == "7": # 사용자가 7번을 선택했다면 

        save_tasks() # 사용자가 원할 때 직접 데이터를 저장할 수 있다.   


    elif choice == "8":

        save_tasks() # 프로그램을 종료하기 전에 데이터를 저장하고 종료 메시지를 보여줍니다. 

        print("Thank you for using Student Task Tracker!")
        print("Goodbye!")


    else: # 1부터 8까지가 아닌 다른 값을 입력하면 잘못된 선택이라는 메시지를 출력합니다.

          # 예를 들어 사용자가 15를 입력하면 이 부분이 실행됩니다.

        print("Invalid choice. Please enter a number from 1 to 8.") 
