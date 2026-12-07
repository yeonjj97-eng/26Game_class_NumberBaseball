# 파일: game/baseball.py
import random

class NumberBaseball:
    
    number_range = list(range(0,10))
    max_attempts = 10
    
    def start(self):
        print('숫자야구게임을 시작하겠습니다!')
        print('숫자 3개를 입력해주세요.')
        print('최대 시도 횟수는 10번입니다.')
        
    def difficulty(self):
        print('난이도를 골라주세요.')
        print('1.쉬움(1~5)')
        print('2.보통(1~7)')
        print('3.어려움(0~9)')
        
        while True:
            level = input('난이도를 선택하세요.')
            if level in ['1','2','3']:
                self.set_difficulty(level)
                return
            else:
                print('1~3 중 선택')
        
    @classmethod    
    def set_difficulty(cls,level):
        if level == '1':
            cls.number_range = list(range(1,6))
        elif level == '2':
            cls.number_range = list(range(1,8))
        elif level == '3':
            cls.number_range = list(range(0,10))
        
    @classmethod
    def get_number_range(cls):
        return cls.number_range
    
    @classmethod
    def get_max_attempts(cls):
        return cls.max_attempts
        
    def random_number(self):
        number = random.sample(self.get_number_range(), 3)
        return ([str(i) for i in number])
