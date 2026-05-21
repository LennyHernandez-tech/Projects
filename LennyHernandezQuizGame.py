import random as rand




play = True




topics = ['Marvel', 'movie', 'sports']
mvlQ1 = 'Who is the leader of the Avengers after Avengers : endgame?'
mvlQ1_a = 'Captain america'
mvlQ1_b = 'Reed Richards'
mvlQ1_c = 'Iron man'
mvlQ1_d = 'None of the above'
mvlQ1Ans = [mvlQ1_a, mvlQ1_b, mvlQ1_c, mvlQ1_d]




mvlQ2 = 'What is the order in which the Fantastic 4 got their powers?'
mvlQ2_a = 'Reed Richards, Ben Grimm, Johnny Storm, Susan Storm'
mvlQ2_b = 'Johnny Storm, Reed Richards, Ben Grimm, Susan Storm'
mvlQ2_c = 'Reed Richards, Johnny Storm, Susan Storm, Ben Grimm'
mvlQ2_d = 'There is no specific order'
mvlQ2Ans = [mvlQ2_a,mvlQ2_b,mvlQ2_c,mvlQ2_d]




mvlQ3 = 'What happened to Iron Man in Avengers: endgame?'
mvlQ3_a = 'Ultron was reprogrammed to kill him'
mvlQ3_b = 'Tony snapped his fingers and could not handle the energy'
mvlQ3_c = 'Tony was named Sorcerer Supreme'
mvlQ3_d = 'Tony merged with a symbiote'
mvlQ3Ans = [mvlQ3_a,mvlQ3_b,mvlQ3_c,mvlQ3_d]


mvlQ4 = 'Who is the brother of Thor?'
mvlQ4_a = 'Loki'
mvlQ4_b = 'Odin'
mvlQ4_c = 'Peter Parker'
mvlQ4_d = 'None of the above'
mvlQ4Ans = [mvlQ4_a,mvlQ4_b,mvlQ4_c,mvlQ4_d]


mvlQ5 = 'What happened to Spiderman at the end of No Way Home?'
mvlQ5_a = 'Spiderman Merged with the venom symbiote'
mvlQ5_b = 'Everyone on earth forgot who spiderman was'
mvlQ5_c = 'Spiderman goes on to travel the multiverse with Dr. Strange'
mvlQ5_d = 'Spiderman reveals his identity'
mvlQ5Ans = [mvlQ5_a,mvlQ5_b,mvlQ5_c,mvlQ5_d]


mvlQuesions = [mvlQ1, mvlQ2, mvlQ3, mvlQ4, mvlQ5]
mvlAnswers = [mvlQ1Ans, mvlQ2Ans, mvlQ3Ans, mvlQ4Ans,mvlQ5Ans]
mvlCorrect = [mvlQ1_d, mvlQ2_d,mvlQ3_b,mvlQ4_a,mvlQ5_b]










movieQ1 = 'Who/What is the most notorious Japanese made monster? '
movieQ1_a = 'Godzilla'
movieQ1_b = 'King kong'
movieQ1_c = 'Cthulu'
movieQ1_d = 'The Leviathan'
movieQ1_e = 'All of the above'
movieQ1Ans = [movieQ1_a,movieQ1_b, movieQ1_c, movieQ1_d,movieQ1_e]


movieQ2 = 'Which slasher franchise is known for the antagonist in a mask?'
movieQ2_a = 'Scream'
movieQ2_b = 'Friday the 13th'
movieQ2_c = 'Halloween'
movieQ2_d = 'All of the above'
movieQ2Ans = [movieQ2_a, movieQ2_b, movieQ2_c, movieQ2_d]


movieQ3 = 'What movie is known for the extraterrestrial creatures who have acidic vomit?'
movieQ3_a = 'Alien'
movieQ3_b = 'Killer clowns from outer space'
movieQ3_c = 'E.T'
movieQ3_d = 'None of the above'
movieQ3Ans = [movieQ3_a, movieQ3_b, movieQ3_c, movieQ3_d]


movieQ4 = 'Which diary of a wimpy kid movies were translated from their respective books?'
movieQ4_a = "Diary of a wimpy kid: Dog days"
movieQ4_b = "Diary of a wimpy kid: Rodrick rules"
movieQ4_c = "Diary of a wimpy kid: Long haul"
movieQ4_d = "All of them"
movieQ4Ans = [movieQ4_a, movieQ4_b, movieQ4_c, movieQ4_d]


movieQ5 = "What movie started the trend of video game adaptations?"
movieQ5_a = "The Sonic movie"
movieQ5_b = "Detective Pikachu"
movieQ5_c = "Mortal kombat"
movieQ5_d = "Super Mario Bros (1993)"
movieQ5Ans = [movieQ5_a, movieQ5_b, movieQ5_c, movieQ5_d ]


movieQuestions = [movieQ1,movieQ2,movieQ3,movieQ4,movieQ5]
movieAnswers = [movieQ1Ans,movieQ2Ans,movieQ3Ans,movieQ4Ans,movieQ5Ans]
movieCorrect = [movieQ1_a, movieQ2_d, movieQ3_a,movieQ4_d,movieQ5_d]






sportsQ1 = 'Who is the all-time leading scorer in NBA history?'
sportsQ1_a = 'Michael Jordan'
sportsQ1_b = 'Kareem Abdul-Jabbar'
sportsQ1_c = 'LeBron James'
sportsQ1_d = 'Kobe Bryant'
sportsQ1Ans = [sportsQ1_a, sportsQ1_b, sportsQ1_c, sportsQ1_d]


sportsQ2 = 'Which team won the first NBA championship in 1947?'
sportsQ2_a = 'Boston Celtics'
sportsQ2_b = 'Philadelphia Warriors'
sportsQ2_c = 'Chicago Bulls'
sportsQ2_d = 'Los Angeles Lakers'
sportsQ2Ans = [sportsQ2_a, sportsQ2_b, sportsQ2_c, sportsQ2_d]


sportsQ3 = 'Who is the best nfl quarterback'
sportsQ3_a = 'Josh Allen'
sportsQ3_b = 'Tom Brady'
sportsQ3_c = 'Lamar Jackson'
sportsQ3_d =  'Brock Purdy'
sportsQ3Ans = [sportsQ3_a,sportsQ3_b,sportsQ3_c,sportsQ3_d]


sportsQ4 = 'Whos is known for being the best to do it in their sport?'
sportsQ4_a = 'Lebron James'
sportsQ4_b = 'Babe Ruth'
sportsQ4_c = 'Tom Brady'
sportsQ4_d = 'All of the above'
sportsQ4Ans = [sportsQ4_a,sportsQ4_b,sportsQ4_c,sportsQ4_d]




sportsQ5 = 'Which sport is known for playing on ice?'
sportsQ5_a = 'Baseball'
sportsQ5_b = 'Hockey'
sportsQ5_c = 'Table Tennis'
sportsQ5_d = 'All of the above'
sportsQ5Ans = [sportsQ5_a,sportsQ5_b,sportsQ5_c,sportsQ5_d]


sportsQuestions = [sportsQ1,sportsQ2,sportsQ3,sportsQ4,sportsQ5]
sportsAnswers = [sportsQ1Ans,sportsQ2Ans,sportsQ3Ans,sportsQ4Ans,sportsQ5Ans]
sportsCorrect = [sportsQ1_c, sportsQ2_b, sportsQ3_b,sportsQ4_d,sportsQ5_b]




def pickQuestions(topic, amount):
    quizQuestions = []
    quizAnswers = []
    quizCorrect = []
    if topic == topics[0]:
        questions = mvlQuesions
        answers = mvlAnswers
        correct = mvlCorrect
    elif topic == topics[1]:
        questions = movieQuestions
        answers = movieAnswers
        correct = movieCorrect
    else:
        questions = sportsQuestions
        answers = sportsAnswers
        correct = sportsCorrect
    for question in range(amount):
        index = rand.randint(0,len(questions)-1)
        quizQuestions.append(questions.pop(index))
        quizAnswers.append(answers.pop(index))
        quizCorrect.append(correct.pop(index))
    return quizQuestions, quizAnswers, quizCorrect


def getResponse(responseList):
    availableLetters = []
    for i in range(len(responseList)):
        print(f'{chr(ord("A") + i)}: {responseList[i]}' )
        availableLetters.append(chr(ord("A")+ i))
    response = input("Enter the lettered response: ").upper()
    while response not in availableLetters:
        response = input("Re-enter the lettered response: ").upper()
    index = availableLetters.index(response)
    return responseList[index]


while play:
    userAnswers = []
    score = 0
    print('Welcome to my quiz game, select a topic: ')
    topic = getResponse(topics)
    numQuestions = int( input( '2/3/4 questions? (2/3/4)') )
    questions, answers, correct = pickQuestions(topic, numQuestions)


    for i in range(numQuestions):
        print(f'{chr(ord("1") + i) }: {questions[i]}')
        userAnswers.append( getResponse(answers[i]))


    for i in range(numQuestions):
        if userAnswers[i] == correct[i]:
            score += 1
    print(f'Congratulations, you got {score} questions correct.')
    play = False


