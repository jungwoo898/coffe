# -*- coding: utf-8 -*-
"""
Created on Wed Feb 19 12:29:32 2025

@author: Admin
스타벅스 매장 리스트에 시군구명을 추가
시군구목록 데이터 => 시군구별 매장 수 , 인구 수 , 사업체 수
통계 데이터 병합
"""
import pandas as pd

# 시군구 목록 데이터 불러오기
seoul_sgg = pd.read_excel('./starbucks_location/files/seoul_sgg_list.xlsx')


# 서울시 스타벅스 매장 목록 데이터 불러오기


seoul_starbucks = pd.read_excel('./starbucks_location/files/seoul_starbucks_list.xlsx')

# 시군구 별 스타벅스 매장 수 세기 : '시군구명', '매장명' => count()
# 히트맵 형태로 만들어버리면 되게 편할것?하긴 숫자가 한눈에 직관적으로 보이긴 하겠다
# pivot_table()
starbucks_sgg_count = seoul_starbucks.pivot_table(index = '시군구명', values='매장명', aggfunc='count').rename(columns ={'매장명':'스타벅스_매장수'})
# 시군구에 대한 애들의 수가 세지게 될 것 # 그러니까 컬럼 이름 바꿔야지

# 서울시 시군구 목록 데이터에 스타벅스 매장 수 데이터를 병합
# merge 함수를 쓰겠다
pd.merge(seoul_sgg, starbucks_sgg_count , how = 'inner' , on = '시군구명')


### 서울시 시군구 목록 데이터에 서울시 시군구별 인구통계 데이터를 병합

ssg_pop = pd.read_excel('./starbucks_location/files/sgg_pop.xlsx')

starbucks_pop_count = ssg_pop.pivot_table(index = '시군구명', values='주민등록인구', aggfunc='count').rename(columns ={'주민등록인구':'시군구별인구통계'})

pd.merge(seoul_sgg, starbucks_pop_count , how = 'inner', on = '시군구명')

### 서울시 시군구 목록 데이터에 서울시 시군구별 사업체 수 통계 데이터를 병합
ssg_biz = pd.read_excel('./starbucks_location/files/sgg_biz.xlsx')

starbucks_s_count = ssg_biz.pivot_table(index = '시군구명', values='사업체수', aggfunc='count').rename(columns ={'사업체수':'시군구별사업체수'})

pd.merge(seoul_sgg, starbucks_s_count , how = 'inner', on = '시군구명')
### 병합 결과를 엑셀 파일로 저장
seoul_sgg.to_excel('./starbucks_location/files/seoul_sgg_stat.xlsx', index=False)
