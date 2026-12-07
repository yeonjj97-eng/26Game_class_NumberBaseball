#파일: main.py 파일
from game.baseball import NumberBaseball
from game.gameplay import GamePlay
from game.hint import Gamehint
from game.result import GameResult


def run():
    baseball = NumberBaseball()
    play = GamePlay()
    hint = Gamehint()
    result = GameResult()

    baseball.start()

    baseball.difficulty()

    number_range = baseball.get_number_range()
    max_attempts = baseball.get_max_attempts()

    answer = baseball.random_number()
    attempts = 0
    history = []
    hint_used = False

    while attempts < max_attempts:
        
            number = play.get_input()
            if not play.check(number, history, number_range):
                continue
            history.append(number)
            guess = list(number)
            strike = play.count_strike(answer,guess)
            ball = play.count_ball(answer,guess)
            out = play.check_out(strike,ball)
        
            result.result(ball,strike,out)
            attempts += 1
            if result.gameover(attempts,max_attempts,strike):
                if strike != 3:
                    print('정답 {}'.format(answer))
                break
            result.count_attempts(attempts, max_attempts)
            if attempts >=3 and not hint_used:
                    hint.hint(answer,attempts)
                    hint_used = True

if __name__ == '__main__':
    run()
