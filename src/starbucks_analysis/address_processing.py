# -*- coding: utf-8 -*-
"""
스타벅스 주소에서 시군구명 추출
"""

import pandas as pd

def process_starbucks_address():
    """
    스타벅스 주소 정보에서 시군구명을 추출하는 함수
    """
    # 스타벅스 리스트 파일 읽기
    seoul_starbucks = pd.read_excel('../../data/processed/seoul_starbucks_list.xlsx', header=0)
    
    # 스타벅스 주소 정보에서 시군구명 추출
    sgg_names = []
    
    # 서울특별시 강남구 연주로 425(역삼동)
    for address in seoul_starbucks['주소']:
        sgg = address.split()[1]
        sgg_names.append(sgg)
        
    seoul_starbucks['시군구명'] = sgg_names
    
    # 엑셀로 저장
    seoul_starbucks.to_excel('../../data/processed/seoul_starbucks_list.xlsx', index=False)
    
    print("스타벅스 주소 처리 완료")

if __name__ == "__main__":
    process_starbucks_address() 