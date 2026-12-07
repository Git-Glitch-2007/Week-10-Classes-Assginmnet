# Week 10 - Classes Assignment
# Collects information about instructors and students, validates it,
# stores each person as a class instance in the college_records list,
# and prints every record at the end.


# ---------------------------------------------------------------
# Validator class: every rule for checking user input lives here
# ---------------------------------------------------------------
class Validator:
    # Characters that are not allowed in a name
    BAD_NAME_CHARS = set('!"@#$%^&*()_=+,<>/?;:[]{}\\')
    # Characters that are not allowed in an email address
    BAD_EMAIL_CHARS = set('!"\'#$%^&*()=+,<>/?;:[]{}\\')

    @staticmethod
    def validate_type(value):
        """Individual must be an instructor or a student."""
        return value.strip().lower() in ("instructor", "student")

    @staticmethod
    def validate_id(value, max_digits):
        """ID must be a number (digits only) with max_digits digits or fewer."""
        value = value.strip()
        return value.isdigit() and len(value) <= max_digits

    @staticmethod
    def validate_student_id(value):
        """Student ID: required, numeric, 7 digits or fewer."""
        return Validator.validate_id(value, 7)

    @staticmethod
    def validate_instructor_id(value):
        """Instructor ID: required, numeric, 5 digits or fewer."""
        return Validator.validate_id(value, 5)

    @staticmethod
    def validate_required(value):
        """Generic 'this field is required' check (not blank)."""
        return value.strip() != ""

    @staticmethod
    def validate_name(value):
        """Name: required, mostly letters, none of the banned characters."""
        value = value.strip()
        if not value:
            return False
        # Reject any banned character
        if any(ch in Validator.BAD_NAME_CHARS for ch in value):
            return False
        # "Primarily letters": letters must be most of the non-space characters
        chars = [ch for ch in value if not ch.isspace()]
        letters = [ch for ch in chars if ch.isalpha()]
        return len(letters) > len(chars) / 2

    @staticmethod
    def validate_email(value):
        """Email: required, mostly alphanumeric, none of the banned characters."""
        value = value.strip()
        if not value:
            return False
        # No spaces and no banned characters
        if any(ch.isspace() or ch in Validator.BAD_EMAIL_CHARS for ch in value):
            return False
        # Basic shape: exactly one @ with something on each side
        if value.count("@") != 1:
            return False
        local, domain = value.split("@")
        if not local or "." not in domain:
            return False
        # "Primarily alphanumeric": alphanumerics must be most of the characters
        alnum = [ch for ch in value if ch.isalnum()]
        return len(alnum) > len(value) / 2


# ---------------------------------------------------------------
# Class hierarchy: Person is the parent, Student/Instructor inherit
# ---------------------------------------------------------------
class Person:
    """Parent class holding what students and instructors share."""

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def displayInformation(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


class Student(Person):
    """Student adds a student ID and a program of study."""

    def __init__(self, name, email, student_id, program):
        super().__init__(name, email)  # reuse parent constructor
        self.student_id = student_id
        self.program = program

    def displayInformation(self):
        print("Type: Student")
        super().displayInformation()  # reuse parent's display
        print(f"Student ID: {self.student_id}")
        print(f"Program of Study: {self.program}")


class Instructor(Person):
    """Instructor adds an ID, last institution, and highest degree."""

    def __init__(self, name, email, instructor_id, institution, degree):
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.institution = institution
        self.degree = degree

    def displayInformation(self):
        print("Type: Instructor")
        super().displayInformation()
        print(f"Instructor ID: {self.instructor_id}")
        print(f"Last Institution: {self.institution}")
        print(f"Highest Degree Earned: {self.degree}")


# ---------------------------------------------------------------
# Helper: keep asking until the validator accepts the answer
# ---------------------------------------------------------------
def ask(prompt, validator, error_message):
    """Prompt repeatedly until validator(value) returns True."""
    while True:
        value = input(prompt).strip()
        if validator(value):
            return value
        print(error_message)


# ---------------------------------------------------------------
# Main program
# ---------------------------------------------------------------
def main():
    college_records = []  # list that stores every Student/Instructor instance

    while True:
        # Step 1: what kind of individual?
        person_type = ask(
            "\nIs this person an instructor or a student? ",
            Validator.validate_type,
            "Please enter either 'instructor' or 'student'.",
        ).lower()

        # Step 2: the fields that depend on the type
        if person_type == "student":
            student_id = ask(
                "Student ID (up to 7 digits): ",
                Validator.validate_student_id,
                "Student ID is required and must be a number of 7 digits or fewer.",
            )
            program = ask(
                "Program of study: ",
                Validator.validate_required,
                "Program of study is required.",
            )
        else:
            instructor_id = ask(
                "Instructor ID (up to 5 digits): ",
                Validator.validate_instructor_id,
                "Instructor ID is required and must be a number of 5 digits or fewer.",
            )
            institution = ask(
                "Last institution graduated from: ",
                Validator.validate_required,
                "Last institution is required.",
            )
            degree = ask(
                "Highest degree earned: ",
                Validator.validate_required,
                "Highest degree is required.",
            )

        # Step 3: fields every individual has
        name = ask(
            "Name: ",
            Validator.validate_name,
            "Name is required, must be mostly letters, and cannot contain "
            "any of these characters: ! \" @ # $ % ^ & * ( ) _ = + , < > / ? ; : [ ] { } \\",
        )
        email = ask(
            "Email address: ",
            Validator.validate_email,
            "Email is required, must be mostly letters/numbers in a valid "
            "name@domain.com form, and cannot contain any of these characters: "
            "! \" ' # $ % ^ & * ( ) = + , < > / ? ; : [ ] { } \\",
        )

        # Step 4: build the right kind of object and append it to the list
        if person_type == "student":
            college_records.append(Student(name, email, student_id, program))
        else:
            college_records.append(
                Instructor(name, email, instructor_id, institution, degree)
            )

        # Step 5: keep going until the user says they are done
        again = ask(
            "\nAdd another person? (yes/no): ",
            lambda v: v.lower() in ("yes", "no", "y", "n"),
            "Please answer yes or no.",
        ).lower()
        if again in ("no", "n"):
            break

    # Step 6: print every entry in college_records
    print("\n===== College Records =====")
    for record in college_records:
        record.displayInformation()
        print("-" * 27)


main()
