# -*- coding: utf-8 -*-
"""
메가커피 분포 분석
"""

from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
import folium
import json

def analyze_mega_coffee():
    """
    메가커피 분포 분석 메인 함수
    """
    # 1. 메가커피 웹사이트 크롤링
    print("메가커피 웹사이트 크롤링 중...")
    mega_list = crawl_mega_coffee()
    
    # 2. 데이터 처리
    print("데이터 처리 중...")
    process_mega_data(mega_list)
    
    # 3. 시각화 생성
    print("시각화 생성 중...")
    create_mega_visualizations()
    
    print("메가커피 분석 완료!")

def crawl_mega_coffee():
    """
    메가커피 웹사이트에서 매장 정보 크롤링
    """
    driver = webdriver.Chrome()
    
    url = 'https://www.mega-mgccoffee.com/store/find/store_search.php?store_search=%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C'
    driver.get(url)
    
    # BeautifulSoup으로 HTML 파서 만들기
    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')
    
    # select()를 이용해 원하는 HTML 태그를 모두 찾아오기
    mega_soup_list = soup.select('div.cont_text_info')
    print(f"총 {len(mega_soup_list)}개의 매장 정보를 찾았습니다.")
    
    mega_list = []
    
    for i in mega_soup_list:
        text = i.text.strip()
        if "중구" in text:
            city = text[5:9].strip()
            mega_list.append(city)
        elif '교통회관' in text:
            city = text[3:7].strip()
            mega_list.append(city)
        else:
            city = text[6:10].strip()
            mega_list.append(city)
    
    mega_list = sorted(mega_list)
    driver.quit()
    
    return mega_list

def process_mega_data(mega_list):
    """
    메가커피 데이터 처리
    """
    df = pd.DataFrame(mega_list, columns=["구 이름"])
    
    # 각 구의 개수 세기
    seoul_mega_df = df["구 이름"].value_counts()
    seoul_mega_df = seoul_mega_df.reset_index()
    seoul_mega_df.columns = ["구 이름", "매장수"]
    
    # 엑셀로 저장
    seoul_mega_df.to_excel('../../data/processed/seoul_mega.xlsx', index=False)
    
    # 다른 데이터와 병합
    merge_with_other_data(seoul_mega_df)

def merge_with_other_data(seoul_mega_df):
    """
    다른 데이터와 병합
    """
    try:
        korean_df = pd.read_excel('../../data/processed/korean.xlsx', thousands=',')
        work_df = pd.read_excel('../../data/processed/work.xlsx')
        
        # '구 이름' → '구'로 컬럼명 수정
        seoul_mega_df.rename(columns={"구 이름": "구"}, inplace=True)
        
        # '구'를 기준으로 병합
        merged_df = seoul_mega_df.merge(korean_df, on="구", how="outer")
        merged_df = merged_df.merge(work_df, on="구", how="outer")
        
        # NaN 값 0으로 채우기
        merged_df.fillna(0, inplace=True)
        
        # 병합된 데이터 저장
        merged_df.to_excel("../../data/processed/merged_data.xlsx", index=False)
        
        print("데이터 병합 완료")
        
    except FileNotFoundError as e:
        print(f"파일을 찾을 수 없습니다: {e}")

def create_mega_visualizations():
    """
    메가커피 시각화 생성
    """
    try:
        # 서울시 시군구별 통계 데이터 불러오기
        seoul_sgg_stat = pd.read_excel('../../data/processed/merged_data.xlsx', thousands=',')
        
        # 서울시 시군구 행정 경계 지도 파일
        sgg_geojson_file_path = '../../src/starbucks_analysis/maps/seoul_sgg.geojson'
        seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))
        
        # 지도 생성
        mega_choropleth = folium.Map(location=[37.573050, 126.979189],
                                    tiles='CartoDB dark_matter',
                                    zoom_start=11)
        
        # 단계구분도 생성
        folium.Choropleth(
            geo_data=seoul_sgg_geo,
            data=seoul_sgg_stat,
            columns=['구', '매장수'],
            key_on='properties.SIG_KOR_NM',
            fill_color='YlGn',
            fill_opacity=0.7,
            line_opacity=0.5
        ).add_to(mega_choropleth)
        
        # 저장
        mega_choropleth.save('../../results/visualizations/mega_choropleth.html')
        
        print("메가커피 시각화 생성 완료")
        
    except Exception as e:
        print(f"시각화 생성 중 오류 발생: {e}")

if __name__ == "__main__":
    analyze_mega_coffee()

