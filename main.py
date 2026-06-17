from fastapi import FastAPI

app = FastAPI(
    title='Provudos API'
)

def catch_errors(func):
    def wrapper():
        try:
            func()
        except Exception as e:
            print(f'Something went wrong!\n{e}')
    return wrapper

@app.get('/')
@catch_errors
def root():
    return {'Message': 'Connected to the API successfully!'}

@app.get('/subject')
@catch_errors
def subjects(subject: str):
    data = {}
    question = ''
    answers = ['', '', '', '']
    correct_answer = ''

    match (subject):
        case 'mathematics':
            ...
        case 'portuguese':
            ...
        case 'physics':
            ...
        case 'chemistry':
            ...
        case 'english':
            ...
        case 'spanish':
            ...
        case 'sociology':
            ...
        case 'history':
            ...
        case 'geography':
            ...
        case 'commonKnowledge':
            ...
        case 'biology':
            ... 
        case 'philosophy':
            ...
        case _:
            return

    data['question'] = question
    data['answers'] = answers
    data['correct_answer'] = correct_answer

    return data