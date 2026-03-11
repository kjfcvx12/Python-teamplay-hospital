import p0_error, p0_file, p1_main as main


def menu():
    p0_error.tryError()
    h=main.hospital()


    while(True):
        print('='*50) 
        print('RedHat Hospital')
        print('='*50)
        print('1. 환자조회\n2. 진료\n3. 종료\n0. 메인화면')
        print('='*50) 
        
        num=input('\n사용하실 메뉴의 번호를 입력해주세요.\n')
        print('='*50)

        if num=='0':
            pass
        elif num=='1':
            h.find()
        elif num=='2':
            check()
        elif num=='3':
            print('프로그램 종료')
            return False  
        else:
            print('\n다시 입력해주세요.\n')

def check():
    with open(p0_file.patList,'r', encoding='utf-8') as f:
        sd=f.read()

        inName = input(f'|{"이름":^20}|')
        if inName in sd:
            print(f"'{inName}' 환자의 기록이 존재합니다.")
            print('='*50)
            
            for sd in f:
                name,jumin,addr,ph=sd.strip().split(',')
                line = f'{name:^20} {jumin:^20} {addr:^20} {ph:^20}\n'
                print(line)
        
        inAge = input(f'|{"나이":^20}|')
        inCh = input(f'|{"진단":^20}|')
        inMed = input(f'|{"처방":^20}|')

        with open(p0_file.doc_patList, 'a', encoding='utf-8') as f:
            f.write(f'{inName},{inAge},{inCh},{inMed}\n')

if __name__=='__main__':
    menu()