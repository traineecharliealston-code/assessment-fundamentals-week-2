

#####
#
# COPY YOUR CODE FROM LEVEL 2 BELOW
#
#####
'''Import modules'''
from datetime import datetime, date
# pylint: disable=redefined-outer-name
# pylint: disable=too-few-public-methods
# pylint: disable=redefined-builtin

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

    def get_assessment_of_type(self, type: str):
        '''Returns number of assessments of specific type'''
        assessment_of_type_list = []
        for assessment in self.assessments:
            if assessment.type == type:
                assessment_of_type_list.append(assessment)
        return assessment_of_type_list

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

#####
#
# COPY YOUR CODE FROM LEVEL 2 ABOVE
#
#####


class Question:
    '''Defines Question class that takes question, chosen_answer, and correct_answer'''
    def __init__(self, question: str, chosen_answer: str, correct_answer: str):
        self.question = question
        self.chosen_answer = chosen_answer
        self.correct_answer = correct_answer


class Quiz:
    '''Defines Quiz class that takes questions, name, type'''
    def __init__(self, questions: list, name: str, type: str):
        self.questions = questions
        self.name = name
        self.type = type


class Marking:
    '''Defines Marking class that takes quiz'''
    def __init__(self, quiz: Quiz) -> None:
        self._quiz = quiz

    def mark(self):
        '''Returns correct marks'''
        questions = self._quiz.questions
        if len(questions) == 0:
            return 0
        mark_sum = 0
        for question in questions:
            if question.chosen_answer == question.correct_answer:
                mark_sum += 1
        return (int((mark_sum/len(questions))*100))

    def generate_assessment(self):
        '''Returns specified Assessment'''
        if self._quiz.type == 'multiple-choice':
            assessment = MultipleChoiceAssessment(self._quiz.name, Marking.mark(self))
        elif self._quiz.type == 'technical':
            assessment = TechnicalAssessment(self._quiz.name, Marking.mark(self))
        else:
            assessment = PresentationAssessment(self._quiz.name, Marking.mark(self))

        return assessment

# questions = [
#     Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
#     Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
#     Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
#     Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
#     Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
# ]
# quiz = Quiz(questions, "Maths Quiz", "multiple-choice")
# marking = Marking(quiz)

# assessment1 = marking.generate_assessment()
# print(isinstance(assessment1, Assessment))
# print(assessment1.type)
# print(marking.mark())
# print(assessment1.calculate_score())


if __name__ == "__main__":
    # Example questions and quiz
    questions = [
        Question("What is 1 + 1? A:2 B:4 C:5 D:8", "A", "A"),
        Question("What is 2 + 2? A:2 B:4 C:5 D:8", "B", "B"),
        Question("What is 3 + 3? A:2 B:4 C:6 D:8", "C", "C"),
        Question("What is 4 + 4? A:2 B:4 C:5 D:8", "D", "D"),
        Question("What is 5 + 5? A:10 B:4 C:5 D:8", "A", "A"),
    ]
    quiz = Quiz(questions, "Maths Quiz", "multiple-choice")

    # Add an implementation for the Marking class below to test your code
