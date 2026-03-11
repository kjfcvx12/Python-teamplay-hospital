import os, p0_file

def tryError():
    try:
        if not os.path.exists('./list'):
            os.makedirs('./list')

        with open(p0_file.patList, 'r', encoding='utf-8') as f:
            pass
                
        with open(p0_file.idList, 'r', encoding='utf-8') as f:
            pass

        with open(p0_file.doc_patList, 'r', encoding='utf-8') as f:
            pass 

        with open(p0_file.presList, 'r', encoding='utf-8') as f:
            pass

        with open(p0_file.resList, 'r', encoding='utf-8') as f:
            pass  

    except FileNotFoundError:
        with open(p0_file.patList, 'w', encoding='utf-8') as f:
            f.write("이름,주민번호,주소,연락처\n")

        with open(p0_file.idList, 'w', encoding='utf-8') as f:
            f.write("이름,Position,ID,비밀번호\n")

        with open(p0_file.doc_patList, 'w', encoding='utf-8') as f:
            f.write("이름,나이,진단,처방\n")

        with open(p0_file.presList, 'w', encoding='utf-8') as f:
            f.write("|{'처방전':^30}|\n")

        with open(p0_file.resList, 'w', encoding='utf-8') as f:
            f.write("이름,예약날짜,예약시간\n")
