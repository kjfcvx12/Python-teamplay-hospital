import p0_file, p0_p0_doctor as doc

def login():
        id=input(f'|{"ID":^10}|')
        pw=input(f'|{"PASSWORD":^10}|')

        with open(p0_file.idList, 'r', encoding='utf-8') as f:
            
            for line in f:
                admin = line.strip().split(',')

                cname,cpo,cid,cpw= admin

                if id==cid and pw==cpw:
                    print(f"\n{id}님, 환영합니다!")
                    if cpo=='doctor':
                        doc.menu()
                        return 'exit'
                    else:
                        return True
            else:
               print("\n아이디 또는 비밀번호가 일치하지 않습니다.")
               return 're'
               
  
if __name__=='__main__':
     login()