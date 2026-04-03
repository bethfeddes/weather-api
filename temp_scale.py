

class Scale:
    SCALES = {"M": "metric", "I": "imperial"}
    
    def __init__(self, scale):
        if scale not in self.SCALES:
            raise ValueError("Invalid input. Please enter 'M' for metric or 'I' for imperial.")
        self.__scale = scale

    @property
    def units(self):
        ''' Return the API parameter for the selected temperature scale.'''
        return self.SCALES[self.__scale]

    @property
    def scale(self): 
        ''' Return the selected temperature scale.'''
        if self.__scale == "M":
            return "C"
        elif self.__scale == "I":
            return "F"
