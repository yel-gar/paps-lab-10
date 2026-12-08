# -*- coding: UTF-8 -*-
from Course import Course
from Person import Person
from typing import List

class Student(Person):
    def getGradeAverage(self) -> float:
        pass

    def enrollCourse(self, aCourse : Course) -> None:
        pass

    def __init__(self):
        super().__init__()
        self.__studentId : String = None
        self.__enrollmentYear : int = None
        self.__groupName : String = None
        self.__submits = []
        """# @AssociationMultiplicity 0..*"""

