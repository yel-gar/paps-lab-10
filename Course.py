# -*- coding: UTF-8 -*-
from Teacher import Teacher
from typing import List

class Course(object):
    def getEnrolledStudents(self) -> List:
        pass

    def isFull(self) -> long:
        pass

    def __init__(self):
        self.__courseCode : String = None
        self.__title : String = None
        self.__credits : int = None
        self.__teachers : List = None
        self.__teaches : Teacher = None
        """# @AssociationMultiplicity 1"""
        self.__includes = []
        """# @AssociationMultiplicity 0..*
        # @AssociationKind Composition"""
        self.__scheduled_by = []
        """# @AssociationMultiplicity 1..*
        # @AssociationKind Aggregation"""

