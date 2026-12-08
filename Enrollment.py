# -*- coding: UTF-8 -*-
from Course import Course
from Student import Student
from typing import List

class Enrollment(object):
    def confirm(self) -> None:
        pass

    def cancel(self) -> None:
        pass

    def __init__(self):
        self.__enrollmentId : long = None
        self.__enrollmentDate : Date = None
        self.__status : String = None
        self.__course : Course = None
        self.__submits : Student = None
        """# @AssociationMultiplicity 1"""
        self.__includes : Course = None
        """# @AssociationMultiplicity 1"""
        self.__produces = []
        """# @AssociationMultiplicity 0..*
        # @AssociationKind Composition"""

