# 파일: game/hint.py
class Gamehint:

    def hint(self, answer, attempts): #힌트

            if attempts >= 3:
                while True:
                    try:
                        
                        choice = input('힌트를 사용하시겠습니까? (y/n)').lower()

                        if choice == 'y':
                            total = sum(int(i) for i in answer)
                            print('세 숫자의 합은 {}입니다.'.format(total))
                            return False

                        elif choice == 'n':
                            print('힌트를 사용하지 않습니다.')
                            return True
                        
                        else:
                            raise ValueError('y 또는 n만 입력하시오.')
                            
                            

                    except ValueError as a:
                        print('error:', a)
