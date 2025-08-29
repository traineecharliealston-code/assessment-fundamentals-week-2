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


# pylint: disable=too-few-public-methods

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


if __name__ == "__main__":
    trainee = Trainee("Sigma", "trainee@sigmalabs.co.uk", date(1990, 1, 1))
    print(trainee)
    print(trainee.get_age())
    trainee.add_assessment(Assessment(
        "Python Basics", "multiple-choice", 90.1))
    trainee.add_assessment(Assessment(
        "Python Data Structures", "technical", 67.4))
    trainee.add_assessment(Assessment("Python OOP", "multiple-choice", 34.3))
    print(trainee.get_assessment("Python Basics"))
    print(trainee.get_assessment("Python Data Structures"))
    print(trainee.get_assessment("Python OOP"))
