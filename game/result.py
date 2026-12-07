# 파일: game/result.py 
class GameResult: #최우인  
    def result(self, ball, strike, out): #볼,스트라이크,아웃 결과 출력
        if strike == 3:
            print('정답!')
        elif out:
            print('아웃!!')
        else:
            print(f'스트라이크:{strike}, 볼:{ball}')
    @staticmethod 
    def count_attempts(attempts, max_attempts): #입력 횟수 및 남은 기회 계산
        remaining = max_attempts - attempts  
        print(f'{remaining}만큼의 횟수가 남아 있습니다.') #사용횟수 표시 
        
    def gameover(self, attempts, max_attempts,strike): #성공, 실패 및 게임 종료 판정
        if strike == 3:
            print('성공!!')
            return True
        elif attempts >= max_attempts:
            print(f'실패!!')
            return True
        return False
