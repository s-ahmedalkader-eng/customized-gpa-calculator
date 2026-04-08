class GPACalculator:
    def __init__(self):
        subjects = {
            "Chemistry": {
                "components": {
                    "Midterm 1": 15, "Midterm 2": 15, "Final Exam": 30,
                    "Quiz 1": 2.5, "Quiz 2": 2.5,
                    "Assignment 1": 2.5, "Assignment 2": 2.5, "Assignment 3": 2.5, "Assignment 4": 2.5,
                    "Practical Lab": 25
                },
                "scores": {}
            },
            "CS": {
                "components": {
                    "Short Lab Exam": 15, "Lab Participation": 5,
                    "Quiz 1": 2.5, "Quiz 2": 2.5, "Term Project": 15,
                    "Midterm Exam": 10, "Final Lab Exam": 10, "Final Exam": 40
                },
                "scores": {}
            },
            "Math": {
                "components": {
                    "Midterm 1": 20, "Midterm 2": 20, "Quiz 1": 5, "Quiz 2": 5,
                    "Assignment 1": 2.5, "Assignment 2": 2.5, "Assignment 3": 2.5, "Assignment 4": 2.5,
                    "Final Exam": 40
                },
                "scores": {}
            },
        }

        for subject in ["Physics", "Drawing", "Design", "Humanities"]:
            subjects[subject] = {
                "components": {
                    "Midterm 1": 20, "Midterm 2": 20, "Quiz 1": 5, "Quiz 2": 5,
                    "Assignment 1": 2.5, "Assignment 2": 2.5, "Assignment 3": 2.5, "Assignment 4": 2.5,
                    "Final Exam": 40
                },
                "scores": {}
            }
        self.subjects = subjects

    def update_score(self, subject, component, score):
        if self.validate(score, subject, component) == False:
            return

        if subject == "CS" and component == "Lab Participation":
            existing_scores = self.subjects[subject]["scores"].get(component, [])
            existing_scores.append(score)
            score = sum(existing_scores) / len(existing_scores)
            self.subjects[subject]["scores"][component] = score
        else:
            self.subjects[subject]["scores"][component] = score
        print(f"Updated {component} in {subject} with score {score}.")

    def validate(self, score, subject, component):
        if subject not in self.subjects:
            print(f"Subject '{subject}' not found.")
            return False
        if component not in self.subjects[subject]["components"]:
            print(f"Component '{component}' not found in {subject}.")
            return False
        max_score = self.subjects[subject]["components"][component]
        if score < 0 or score > 100:
            print("Score must be between 0 and 100.")
            return False
        if score > max_score:
            print(f"Score must not exceed the maximum of {max_score}% for {component}.")
            return False
        return True

    def progress(self, subject):
        total_weight = self.total_weight(subject)
        weighted_score = 0
        for component, weight in self.subjects[subject]["components"].items():
            score = self.subjects[subject]["scores"].get(component, 0)
            weighted_score += score * (weight / 100)
        return round((weighted_score / total_weight) * 100, 2)

    def display_progress(self):
        print("\nSubject Progress Report:")
        for subject in self.subjects:
            progress = self.progress(subject)
            print(f"{subject}: {progress}% completed.")

    def list_subjects(self):
        print("\nSubjects Available:")
        for idx, subject in enumerate(self.subjects.keys(), start=1):
            print(f"{idx}. {subject}")

    def show(self, subject):
        if subject not in self.subjects:
            print(f"Subject '{subject}' not found.")
            return
        print(f"\nComponents for {subject}:")
        for component in self.subjects[subject]["components"]:
            status = "Completed" if component in self.subjects[subject]["scores"] else "Remaining"
            print(f"- {component}: {status}")

    def reset_subject(self, subject):
        if subject not in self.subjects:
            print(f"Subject '{subject}' not found.")
            return
        self.subjects[subject]["scores"] = {}
        print(f"All scores for {subject} have been reset.")

    def total_weight(self, subject):
        return sum(self.subjects[subject]["components"].values())

    def predict_grade(self, subject, target_percentage):
        if subject not in self.subjects:
            print(f"Subject '{subject}' not found.")
            return
        total_weight = self.total_weight(subject)
        current_progress = self.progress(subject)
        completed_weight = sum(
            self.subjects[subject]["components"][comp]
            for comp in self.subjects[subject]["scores"]
        )
        remaining_weight = total_weight - completed_weight
        if remaining_weight == 0:
            print("No remaining components to improve grade.")
            return
        required_percentage = ((target_percentage / 100) * total_weight - current_progress * (
                    completed_weight / 100)) / (remaining_weight / 100)
        print(
            f"To achieve {target_percentage}%, you need an average of {required_percentage:.2f}% in remaining components.")

calculator = GPACalculator()
while True:
    print("\n--- GPA Calculator Menu ---")
    print("1. Update Score")
    print("2. View Progress")
    print("3. Predict Grade")
    print("4. Show Components")
    print("5. Reset Subject")
    print("6. Exit")
    choice = input("Enter your choice (1-6): ").strip()

    if choice == "1":
        calculator.list_subjects()
        subject_idx = int(input("Enter the subject index: ").strip()) - 1
        subjects = list(calculator.subjects.keys())
        if subject_idx < 0 or subject_idx >= len(subjects):
            print("Invalid subject index.")
            continue
        subject = subjects[subject_idx]
        print("Components:")
        for component in calculator.subjects[subject]["components"]:
            print(f"- {component}")
        component = input("Enter the component name: ").strip()
        try:
            score = float(input(f"Enter the score for {component}: "))
            calculator.update_score(subject, component, score)
        except ValueError:
            print("Invalid score entered. Please enter a number.")

    elif choice == "2":
        calculator.display_progress()

    elif choice == "3":
        calculator.list_subjects()
        subject_idx = int(input("Enter the subject index: ").strip()) - 1
        subjects = list(calculator.subjects.keys())
        if subject_idx < 0 or subject_idx >= len(subjects):
            print("Invalid subject index.")
            continue
        subject = subjects[subject_idx]
        try:
            target_percentage = float(input("Enter the target percentage: "))
            calculator.predict_grade(subject, target_percentage)
        except ValueError:
            print("Invalid percentage. Please enter a number.")

    elif choice == "4":
        calculator.list_subjects()
        subject_idx = int(input("Enter the subject index: ").strip()) - 1
        subjects = list(calculator.subjects.keys())
        if subject_idx < 0 or subject_idx >= len(subjects):
            print("Invalid subject index.")
            continue
        subject = subjects[subject_idx]
        calculator.show(subject)

    elif choice == "5":
        calculator.list_subjects()
        subject_idx = int(input("Enter the subject index to reset: ").strip()) - 1
        subjects = list(calculator.subjects.keys())
        if subject_idx < 0 or subject_idx >= len(subjects):
            print("Invalid subject index.")
            continue
        subject = subjects[subject_idx]
        calculator.reset_subject(subject)

    elif choice == "6":
        print("Exiting the GPA Calculator. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
