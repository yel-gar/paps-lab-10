# -*- coding: UTF-8 -*-
from Enrollment import Enrollment
from Teacher import Teacher
from typing import List

class Grade(object):
    def getLetterGrade(self) -> String:
        pass

    def isPassed(self) -> long:
        pass

    def __init__(self):
        self.__gradeId : long = None
        self.__value : int = None
        self.__assessmentType : String = None
        self.__gradedAt : Date = None
        self.__enrollment : Enrollment = None
        self.__produces : Enrollment = None
        """# @AssociationMultiplicity 1"""
        self.__assigns : Teacher = None
        """# @AssociationMultiplicity 1"""

