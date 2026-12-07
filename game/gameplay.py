# 파일: game/gameplay.py

class GamePlay:
    def get_input(self):
        return input('3자리 숫자를 입력하세요.')
        
    def check(self, number, history, number_range):
            try:
                for i in number:
                    if i not in ['0','1','2','3','4','5','6','7','8','9']:
                        raise ValueError('숫자를 입력하세요.')
                if len(number) != 3:
                    raise ValueError('3자리로 입력하세요.')
                if len(set(number)) != 3:
                    raise ValueError('중복된 숫자가 있습니다.')
                if number in history:
                    raise ValueError('이전에 입력한 숫자 조합입니다.')
                for j in number:
                    if int(j) not in number_range: #여기 number_range 정답
                        raise ValueError('난이도 숫자 범위를 확인하세요.')
                return True
            except ValueError as e:
                print('error:',e)
                return False
                
    
    @staticmethod
    def count_ball(answer, guess):
        ball = 0
        for i in range(3):
            if guess[i] in answer and guess[i] != answer[i]:
                ball += 1
        return ball
        
    
    @staticmethod
    def count_strike(answer, guess):
        strike = 0
        for i in range(3):
            if guess[i] in answer and guess[i] == answer[i]:
                strike += 1
        return strike
    
    @staticmethod
    def check_out(strike, ball):
        return ball==0 and strike==0
