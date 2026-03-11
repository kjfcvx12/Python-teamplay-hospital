import p0_file

def creAcc():
    print('계정생성')
    while True:
        idch=0

        name=input(f'|{"이름":<20}|')
        
        while True:
            print('의사면 d, 아니면 n을 입력해주세요.')
            position=input(f'|{"Position":<20}|')

            if position=='d' or position=='n':
                if position=='d':
                    pos='doctor'
                else:
                    pos='nurse'

                    
                break


        id=input(f'|{"ID":<20}|')
        pw=input(f'|{"PASSWORD":<20}|')


        with open(p0_file.idList,'r', encoding='utf-8') as f:
            admin=f.readlines()
            for i in admin:
                data= i.strip().split(',')
                sid=data[2]
                
                if id == sid:
                    print("\n동일한 ID가 존재합니다. 다른 ID를 사용해주세요")
                    idch+=1
                    break
            
        if idch!=0:
            continue

        acc=f'{name},{pos},{id},{pw}'
        conf=input(f'{acc}로 등록하시겠습니까? Y or N\n')

        if conf=='Y' or conf=='y':
            with open(p0_file.idList,'a', encoding='utf-8') as f:
                f.writelines(f'{acc}\n')
                print("\n계정이 등록되었습니다.")
                break
        

        

def remAcc():
    newAdmin=[]

    print('계정삭제')
    name=input(f'|{"Name":<10}|')
    id=input(f'|{"ID":<10}|')

    with open(p0_file.idList,'r', encoding='utf-8') as f:
        admin=f.readlines()
        
        for i in admin:
            data= i.strip().split(',')
            sname=data[0]
            sid=data[2]

            if name==sname and id == sid:
                print('계정 삭제')
                continue
            
            newAdmin.append(i)

    with open(p0_file.idList,'w', encoding='utf-8') as f:
        f.writelines(newAdmin)


if __name__=='__main__':
    #creAcc()
    remAcc()