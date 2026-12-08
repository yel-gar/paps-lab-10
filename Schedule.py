# -*- coding: UTF-8 -*-
from Course import Course
from typing import List

class Schedule(object):
    def getDuration(self) -> int:
        pass

    def __init__(self):
        self.__scheduleId : long = None
        self.__weekday : String = None
        self.__startTime : Time = None
        self.__room : String = None
        self.__course : Course = None
        self.__scheduled_by : Course = None
        """# @AssociationMultiplicity 1"""

