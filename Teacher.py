# -*- coding: UTF-8 -*-
from Course import Course
from Enrollment import Enrollment
import Person
from typing import List

class Teacher(Person):
    def assignCourse(self, aCourse : Course) -> None:
        pass

    def gradeEnrollment(self, aEnrollment : Enrollment) -> None:
        pass

    def __init__(self):
        super().__init__()
        self.__teacherId : String = None
        self.__department : String = None
        self.__academicDegree : String = None
        self.__teaches = []
        """# @AssociationMultiplicity 0..*"""
        self.__assigns = []
        """# @AssociationMultiplicity 0..*"""

