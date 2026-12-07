# Number Baseball Game

컴퓨터가 랜덤으로 설정한 세자리 숫자를 기회안에 맞히는 게임입니다.

## 실행 방법
```python
!git clone https://github.com/yeonjj97-eng/26Game_class_NumberBaseball.git
```

## 하는 방법

1.먼저 난이도를 설정합니다.
2.난이도에 맞춰 숫자의 범위를 설정합니다.
3.총 10번의 기회 안에 컴퓨터가 생각하는 세자리 숫자를 맞힙니다.

### 게임 실행
python main.py
# 모듈 & 클래스 & 메서드설명 
## baseball.py (게임 시작 모듈)

-NumberBaseball (게임 시작 전을 작성 하는 클래스)

-start (게임 시작을 나타내는 인스턴스 메서드)

-difficulty (난이도를 설정하는 인스턴스 메서드)

-set_difficulty (난이도에 따른 숫자 범위를 설정하는 클래스 메서드)

-get_number_range (숫자의 범위를 가져오는 클래스 메서드)

-get_max_attempts (플레이어의 최대 기회를 가져오는 클래스 메서드)

-random_number (컴퓨터의 랜덤 숫자를 뽑기 위한 인스턴스 메서드)

## game.py (게임 실행 모듈)
-GamePlay (전체적인 게임 실행을 위한 클래스)

-get_input (플레이어의 숫자를 입력하는 인스턴스 메서드)

-check (오류를 나타내는 인스턴스 메서드)

-count_ball (볼의 개수를 계산하는 정적 메서드)

-count_strike (스트라이크의 개수를 계산하는 정적 메서드)

-check_out (아웃을 판정하는 정적 메서드)

## hint.py (게임 힌트 모듈)
-Gamehint (게임 힌트를 알려주는 클래스)

-hint (사용기회가 3회 이상일 때 힌트를 알려주는 인스턴스 메서드)

## result.py (게임 결과 모듈)
-GameResult (결과를 보여주는 클래스)

-result (결과를 나타내는 인스턴스 메서드)

-count_attempts (시도 횟수를 출력하는 정적 메서드)

-gameover (성공과 실패의 결과를 나타내는 인스턴스 메서드)

## main.py (게임 출력 모듈)
각 모듈의 클래스를 불러와 게임을 출력하는 모듈입니다.

핵심 코드 

baseball = NumberBaseball()

play = GmaePlay()

hint = Gamehint()

result = GameResult()

각 클래스에 객체를 생성한 뒤 메서드를 호출하고 다음 순서대로 게임을 진행 합니다.

1.사용자가 난이도를 설정합니다.

2.난이도 따른 랜덤 숫자 설정

3.사용 숫자 입력 및 예외 처리

4.볼,스트라이크,아웃 결과 처리

5.기회 3회 이상 후 힌트 처리

6.결과 제공 및 남은 기회 횟수 처리

기능별로 작성한 코드를 main.py 모듈에서 실행 하고 코드에 역할을 구분하고 재사용함으로서 게임을 만들었습니다.
