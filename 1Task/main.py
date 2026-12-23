def process_student(name, age, grades):
    all_marks = []
    for i,j in grades.items():
        print(j)
        all_marks.extend(j)
    
    if(len(all_marks) == 0):
        return "There is no marks"
    
    avg = sum(all_marks)/len(all_marks)
    return f"Студент {name}, возраст {age}, средний балл {avg}"

def main():
    grades = {
        "Математика": [4, 5, 4],
        "Русский" : [2, 3, 2],
    }
    print(process_student("Илья", 18, grades))

if __name__ == "__main__":
    main() 