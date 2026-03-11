import p0_error, p0_login, p0_account

def logmenu():
     p0_error.tryError()

     while(True):
        print('='*50) 
        print('RedHat Hospital')
        print('='*50)
        print('1. 로그인\n2. 계정생성\n3. 계정삭제\n4. 종료\n0. 메인화면')
        print('='*50) 
    
        num=input('\n사용하실 메뉴의 번호를 입력해주세요.\n')
        print('='*50)

        if num=='0':
            pass
        elif num=='1':
            re=p0_login.login()
            if re=='re':
                pass
            elif re=='exit':
                return False
            else:
                return True
        elif num=='2':
            p0_account.creAcc()
            pass
        elif num=='3':
            p0_account.remAcc()
            pass
        elif num=='4':
            print('프로그램 종료')
            return False  
        else:
            print('\n다시 입력해주세요.\n')

def mainMenu():
    print('='*50) 
    print('RedHat Hospital')
    print('='*50)
    print('1. 회원조회\n2. 진료접수\n3. 예약\n4. 수납\n5. 종료\n0. 메인화면')
    print('='*50) 


if __name__=='__main__':
    logmenu()