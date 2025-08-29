'''Import modules'''
from datetime import datetime, date


YEAR = datetime.now().year
MONTH = datetime.now().month
DAY = datetime.now().day
class Trainee:
    '''Defines Trainee class that takes name, email, and date_of_birth'''
    def __init__(self, name: str, email: str, date_of_birth: date):
        self.name = name
        self.email = email
        self.date_of_birth = date_of_birth
        self.assessments = []

    def get_age(self):
        '''Returns Trainee age'''
        if self.date_of_birth.month < MONTH:
            return datetime.now().year-self.date_of_birth.year
        if self.date_of_birth.month > MONTH:
            return YEAR-self.date_of_birth.year-1
        if self.date_of_birth.day < DAY:
            return YEAR-self.date_of_birth.year
        return YEAR-self.date_of_birth.year

    def add_assessment(self, assessment):
        '''Appends assessment to assessments'''
        if not isinstance(assessment, Assessment):
            raise TypeError('Not an Assessment object')
        self.assessments.append(assessment)

    def get_assessment(self, name: str):
        '''Returns specific Assessment'''
        for assess in self.assessments:
            if name == assess.name:
                return assess
        return None

# pylint: disable=redefined-builtin
    def get_assessment_of_type(self, type: str):
        '''Returns number of assessments of specific type'''
        assessment_of_type_list = []
        for assessment in self.assessments:
            if assessment.type == type:
                assessment_of_type_list.append(assessment)
        return assessment_of_type_list

# pylint: disable=too-few-public-methods
# pylint: disable=redefined-builtin
class Assessment:
    '''Defines Assessment class that takes name, type, and score'''
    def __init__(self, name: str, type: str, score: float):
        if type not in ['multiple-choice', 'technical', 'presentation']:
            raise ValueError('Not valid assessment type')
        if score < 0 or score > 100:
            raise ValueError('Not valid score')
        self.name = name
        self.type = type
        self.score = score


#####
#
# COPY YOUR CODE FROM LEVEL 1 ABOVE
#
#####


class MultipleChoiceAssessment(Assessment):
    '''Defines MultipleChoiceAssessment subclass'''
    def __init__(self, name, score):
        super().__init__(name, 'multiple-choice', score)

    def calculate_score(self):
        '''Returns score'''
        return self.score * 0.7

class TechnicalAssessment(Assessment):
    '''Defines TechnicalAssessment subclass'''
    def __init__(self, name, score):
        super().__init__(name, 'technical', score)

    def calculate_score(self):
        '''Returns score'''
        return self.score

class PresentationAssessment(Assessment):
    '''Defines PresentationAssessment subclass'''
    def __init__(self, name, score):
        super().__init__(name, 'presentation',score)

    def calculate_score(self):
        '''Returns score'''
        return self.score * 0.6

if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(MultipleChoiceAssessment(
        "Python Basics", 90.1))
    trainee.add_assessment(TechnicalAssessment(
        "Python Data Structures", 67.4))
    trainee.add_assessment(MultipleChoiceAssessment("Python OOP", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))
