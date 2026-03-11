# 클래스/ c(create), r(read), u(update), d(delete) 중 하나는 있어야함
# 파일 저장/ 역할분담

#로그인
#   간호사
#       1. 환자 조회
#           환자 개인정보 조회
#               환자 정보
#               환자신규등록
#                   환자 개인정보
#                       이름 name                       
#                       주민번호 jumin
#                       주소 address                      
#                       연락처 phone
#       2. 진료접수(의사마다 대기자 리스트가 있어야 함 글로벌로)  
#           의사 지정
#       3.예약    
#           예약자 등록(날짜별{시간대:이름} 딕셔너리를 리스트로 저장
#       4.수납
#           처방전 조회→출력
#           진료비 결제
#   의사
#       0.환자별 진료기록 등록/처방전 작성
#           환자 조회
#           진료기록 작성    
#           처방전 작성

import p0_file, p1_menu
import webbrowser
import os
from datetime import datetime, timedelta


class hospital:
    def __init__(self):
        self.waitList={}
        self.docNum={}
        

    def main(self):
        if p1_menu.logmenu():
            while(True):
                
                p1_menu.mainMenu()
        
                num=input('\n사용하실 메뉴의 번호를 입력해주세요.\n')
                print('='*50)

                if num=='0':
                    pass
                elif num=='1':
                    self.find()
                elif num=='2':
                    self.choice()
                elif num=='3':
                    self.rese()
                elif num=='4':
                    self.money()
                elif num=='5':
                    print('프로그램 종료')
                    break
                else:
                    print('\n다시 입력해주세요.\n')
            

        
    def padd(self,name):
        jumin=input(f'|{"주민번호":^20}|')
        address=input(f'|{"주소":^20}|')
        phone=input(f'|{"전화번호":^20}|')

        with open(p0_file.patList,'a', encoding='utf-8') as f:
            data=f'{name},{jumin},{address},{phone}\n'
            f.write(data)

    def find(self):
        with open(p0_file.patList,'r', encoding='utf-8') as f:
            sd=f.read()
            
                
            if len(sd.split('\n'))<2:
                print("첫 환자입니다.")
                print('='*50) 
                inname = input(f'|{"이름":^20}|')
                self.padd(inname)
                return
                
            inname = input(f'|{"이름":^20}|')
            if inname in sd:
                print(f"'{inname}' 환자의 기록이 존재합니다.")
                print('='*50)
                with open(p0_file.patList,'r', encoding='utf-8') as f: 
                    for i in f:
                        name,jumin,addr,ph=i.strip().split(',')
                        line = f'{name:^30} {jumin:^30} {addr:^30} {ph:^30}\n'
                        print(line)
            else:
                print("찾는 환자가 없습니다.")
                print('='*50) 
                self.padd(inname)

    def choice(self):
        with open(p0_file.idList,'r', encoding='utf-8') as f:
            print('='*50)
            num=1
            
            for i in f:
                name,ps,id,pw=i.strip().split(',')
                
                if ps == 'doctor':
                    print(f'|{num:^20}||{name:^20}|')
                    
                    self.docNum[str(num)] = name
                        
                    if name not in self.waitList:
                        self.waitList[name] = []
                    
                    num += 1
                
            if not self.docNum:
                print("현재 근무 중인 의사가 없습니다.")
                return

            c = input("\n의사 번호 선택: ")
            if c in self.docNum:
                dName = self.docNum[c]
                pName = input("환자 이름: ")
                self.waitList[dName].append(pName)
                print(f"\n[{dName}] 의사 대기열에 [{pName}]님 추가됨.")
                print(f"현재 대기 인원: {len(self.waitList[dName])}명")
            else:
                print("잘못된 번호입니다.")


    def rese(self):
        now = datetime.now()
        resLast= now + timedelta(days=30)
        today=datetime(now.year, now.month, now.day)
        reIn=input('예약 날짜 (MM-DD): ')
        
        resDate = datetime.strptime(f'{now.year}-{reIn}', '%Y-%m-%d')
            

        if resDate < now:
            print('이전 날짜는 예약할 수 없습니다.')
        elif resDate > resLast:
            print(f'한 달 이내({resLast.strftime("%m-%d")})일까지 예약 가능합니다.')
        else:
            time = input('예약 시간 : ')
            name = input('이름 : ')
            line=f'{reIn}, {time}, {name}'
            print(f'{line}님 예약이 접수되었습니다.')

        with open(p0_file.resList, 'a', encoding='utf-8') as f:
            f.write(f'{line}\n')


    def money(self):
        print('='*50)
        name=input('환자 이름 : ')
        
        with open(p0_file.doc_patList, 'r', encoding='utf-8') as f:
            for sd in f:
                if name in sd:
                    inName,inAge,inCh,inMed=sd.strip().split(',')
                    line = f"|{'처방전':^30}|\n{'='*30}\n환자명: {inName:<10}\n증상: {inCh:<20}\n처방: {inMed:<20}\n{'='*30}\n"
                    print(line)

                    with open(p0_file.presList, 'w', encoding='utf-8') as f:
                        f.write(line)
                        path = os.path.abspath(p0_file.abspresList)
                        webbrowser.open_new('file://' + path)

        print('='*50)
        pay=input('결졔수단 카드 c or 현금 m : ')
        if pay=='c':
            print('카드 결제되었습니다.')
        else:
            print('현금 결제되었습니다.')


if __name__=='__main__':
    h=hospital()
    h.main()

        

