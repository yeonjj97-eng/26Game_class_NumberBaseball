# NumberBaseball Game

컴퓨터가 랜덤으로 설정한 세 자리 숫자를 10번의 기회 안에 맞히는 게임.

## 게임 규칙

| 판정 | 뜻 |
|---|---|
| **스트라이크** | 숫자와 자리가 모두 맞음 |
| **볼** | 숫자는 있지만 자리가 다름 |
| **아웃** | 맞는 숫자가 하나도 없음 |

예시: 정답이 `351`이고 `317`을 입력 --> **1 스트라이크 1 볼**

## 실행 방법 (Usage Example)

터미널

```bash
git clone https://github.com/adsfk/26Game_class_NumberBaseball.git
cd 26Game_class_NumberBaseball
python main.py
```

Google Colab

```python
!git clone https://github.com/adsfk/26Game_class_NumberBaseball.git
%cd 26Game_class_NumberBaseball
%run main.py
```

## 플레이 방법

1. 난이도 선택.
2. 난이도에 맞춰 숫자의 범위가 정해짐.
   - `1` 쉬움: 1 ~ 5
   - `2` 보통: 1 ~ 7
   - `3` 어려움: 0 ~ 9
3. 총 10번의 기회 안에 컴퓨터가 생각하는 서로 다른 세 자리 숫자를 예측.
4. 3번 이상 시도하면 힌트(세 숫자의 합)를 사용할 수 있음.

숫자가 아닌 값, 3자리가 아닌 값, 중복된 숫자, 범위 밖 숫자, 이미 입력한 숫자를 넣으면 기회가 줄지 않고 다시 입력받음.

## 파일 구성

```
26Game_class_NumberBaseball/
├── README.md
├── main.py
└── game/
    ├── __init__.py
    ├── baseball.py
    ├── gameplay.py
    ├── hint.py
    └── result.py
```

## 모듈 & 클래스 & 메서드 설명

### `game/baseball.py` (게임 시작 모듈)

**NumberBaseball**: 게임 시작 전 준비를 담당하는 클래스

- `start`: 게임 시작 안내를 출력하는 인스턴스 메서드
- `difficulty`: 난이도를 입력받는 인스턴스 메서드
- `set_difficulty`: 난이도에 따른 숫자 범위를 설정하는 클래스 메서드
- `get_number_range`: 숫자의 범위를 가져오는 클래스 메서드
- `get_max_attempts`: 플레이어의 최대 기회를 가져오는 클래스 메서드
- `random_number`: 컴퓨터의 랜덤 숫자를 뽑는 인스턴스 메서드

### `game/gameplay.py` (게임 진행 모듈)

**GamePlay**: 한 턴의 입력과 판정을 담당하는 클래스

- `get_input`: 플레이어의 숫자를 입력받는 인스턴스 메서드
- `check`: 입력값을 검사하고 잘못된 경우 오류 메시지를 출력하는 인스턴스 메서드
- `count_ball`: 볼의 개수를 계산하는 정적 메서드
- `count_strike`: 스트라이크의 개수를 계산하는 정적 메서드
- `check_out`: 아웃을 판정하는 정적 메서드

### `game/hint.py` (게임 힌트 모듈)

**Gamehint**: 게임 힌트를 알려주는 클래스

- `hint`: 3번 이상 시도했을 때 세 숫자의 합을 알려주는 인스턴스 메서드

### `game/result.py` (게임 결과 모듈)

**GameResult**: 결과를 보여주는 클래스

- `result`: 스트라이크, 볼, 아웃 결과를 출력하는 인스턴스 메서드
- `count_attempts`: 남은 기회를 출력하는 정적 메서드
- `gameover`: 성공과 실패를 판정하는 인스턴스 메서드

### `game/__init__.py`

`game` 폴더를 패키지로 인식시키는 파일.

### `main.py` (게임 실행 파일)

각 모듈의 클래스를 불러와 게임 실행.

## 핵심 코드

```python
baseball = NumberBaseball()
play = GamePlay()
hint = Gamehint()
result = GameResult()
```

각 클래스의 객체를 생성하고 메서드를 호출해 다음 순서대로 게임 진행.

1. 사용자가 난이도를 설정
2. 난이도에 따른 랜덤 숫자 생성
3. 숫자 입력 및 예외 처리
4. 볼, 스트라이크, 아웃 판정 및 결과 출력
5. 성공 / 실패 확인 및 남은 기회 출력
6. 3번 이상 시도 후 힌트 처리

기능별로 작성한 코드를 `main.py`에서 실행하여, 코드의 역할을 구분하고 재사용할 수 있도록 게임 구성.

## 사용한 라이브러리

- `random` (파이썬 표준 라이브러리): 랜덤 숫자 생성에 `random.sample()` 사용
