import random
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from mpl_toolkits.mplot3d import Axes3D #these are all the libraries I will be using

#copy pasted from my other fie which i forgot to add into github

question_database = {
    "Python": [   # this is the set of questions for the Python related quiz
        {"question": "How do python files usually end?", "options": [".py", ".python", ".pt", ".pyt"], "answer": ".py"}, # all of the things at the end of lines are used for multiple choice questions when the quiz will beign
        {"question": "Which keyword is used to create a function in Python?", "options": ["func", "define", "def", "function"], "answer": "def"},
        {"question": "What does the print() function do in Python?", "options": ["Counts items", "Adds numbers", "Loops list", "Stops code"], "answer": "Counts items",}
    ],
    "JavaScript": [ # this is the set of questions for the Javascript related quiz
        {"question":"Which symbol is used for comments or annotations in JavaScript?"},
        {"question":"How do you create a variable in JavaScript?"},
        {"question":"What is used to print something in JavaScript?"}
    ]
}
# below are variables that will be important for my 3D graph point plotting
scores = []
correct_count = []
attempted_count = []

def get_user_preferences():
    print("Hello! Welcome to the revolutionary personalized ccoing quiz!") #introduction to the code
    name = input("Lets begin! Whats your name?") #perosnalzied questions start
    print("Hello {name}! Lets continue personalizing your quiz.")
    language = input("Which programming language do you code with? Or which programming language do you know the most about? (Python / Javascript): ").strip()
    while language not in question_database: #if the person chooses an invalid option - this is a loop back to choose one from the list
        print("Sorry the language you have listed is not currently an option, we only support Python and Javascript currently")
        language = input("Please choose between JavaScript or Python: ").strip()
    return name, language

def ask_question(questions): #function which will run the quiz questions
    score = 0
    total_attempts = 0
    total_correct = 0        #all of these variables will start at 0

    for q in questions: #will go through each question for the chosen language
        print("\n" + q["question"])

        i = 1
        for option in q["options"]:
            print(str(i) + ". " + option)
            i = i + 1

        answer = input("Choose a number: ")

        if answer.isdigit():
            answer = int(answer)
            if answer >=1 and answer <= len(q["options"]):
                total_attempts = total_attempts + 1
                if q["options"][answer - 1] == q["answer"]:
                    print("correct")
                    score = score + 10
                    total_correct = total_correct + 1
                else:
                    print("Wrong! The correct answer to the question was:", ["answer"]) #answer prompt / if the suer gets it incorrect what the code will say
            else:
                print("That number you chose is not on the list") #answer prompt / this is if the user states soemthing that is not listed on the options list
        else:
            print("That is not a number!") #last answer prompt / the code will again warn the user saying that this is not a number

        scores.append(score)
        correct_count.append(total_correct)
        attempted_count.append(total_attempts)

    return score, total_correct, total_attempts

def show_graph(name):  #replacing old graph with a interactable 3d graph which can be opened in a broswer and iteractable
    fig = go.Figure(data=[go.Scatter3d(
        x=attempted_count,
        y=correct_count,
        z=scores,
        mode='markers',
        marker=dict(size=6, color=scores, colorscale='virvidis', opacity=0.8)
    )])

    fig.update_layout(
        scene=dict(
            xaxis_title='Your Attempts', #what the x axis will display
            yaxis_title='Correct Answers', #what the y axis will display
            zaxis_title='Your Final Score!', #what the z axis will display
        ),
        title="3D Graph Quiz Results for {name}" #personalized touch adding the users name
    )

    fig.show()

#replaced whole section with a 3d graph to be opened in your browser

if __name__ == "__main__": #im getting an error when running the code and this part doesnt work / I will do research on why this can be
    name, language = get_user_preferences()
    print("Great", name, "you chose", language, "Lets get your quiz started!")
    score, correct, attempts = ask_question(question_database[language])

    print("Quiz Finished! Good Job ")
    print("Your Final Score is:", score)
    print("Correct Answers:", correct, "/", attempts)

show_graph(name)

#today I will work on this draft code - make it ooen in a browser and etc / just add more functions overall