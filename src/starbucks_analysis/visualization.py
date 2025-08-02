# -*- coding: utf-8 -*-
"""
스타벅스 시각화
"""

import pandas as pd
import folium
import json

def create_visualizations():
    """
    스타벅스 관련 시각화를 생성하는 함수
    """
    print("스타벅스 시각화를 생성합니다...")
    
    # 분석 결과 데이터 로드
    starbucks_data = pd.read_excel('../../data/processed/starbucks_analysis_results.xlsx')
    
    # 1. 단계구분도 생성
    create_choropleth_map(starbucks_data)
    
    # 2. 버블맵 생성
    create_bubble_map(starbucks_data)
    
    # 3. 평균 기준 버블맵 생성
    create_mean_bubble_map(starbucks_data)
    
    print("스타벅스 시각화 생성이 완료되었습니다.")

def create_choropleth_map(starbucks_data):
    """
    스타벅스 매장 분포 단계구분도 생성
    """
    try:
        # 서울시 시군구 행정 경계 지도 파일
        sgg_geojson_file_path = '../../src/starbucks_analysis/maps/seoul_sgg.geojson'
        seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))
        
        # 지도 생성
        starbucks_choropleth = folium.Map(location=[37.573050, 126.979189],
                                         tiles='CartoDB dark_matter',
                                         zoom_start=11)
        
        # 단계구분도 생성
        folium.Choropleth(
            geo_data=seoul_sgg_geo,
            data=starbucks_data,
            columns=['시군구명', '스타벅스_매장수'],
            key_on='properties.SIG_KOR_NM',
            fill_color='YlGn',
            fill_opacity=0.7,
            line_opacity=0.5
        ).add_to(starbucks_choropleth)
        
        # 저장
        starbucks_choropleth.save('../../results/visualizations/starbucks_choropleth.html')
        print("단계구분도 생성 완료: starbucks_choropleth.html")
        
    except Exception as e:
        print(f"단계구분도 생성 중 오류: {e}")

def create_bubble_map(starbucks_data):
    """
    스타벅스 매장 위치 버블맵 생성
    """
    try:
        # 서울시 시군구 행정 경계 지도 파일
        sgg_geojson_file_path = '../../src/starbucks_analysis/maps/seoul_sgg.geojson'
        seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))
        
        # 지도 생성
        starbucks_bubble = folium.Map(location=[37.573050, 126.979189],
                                     tiles='CartoDB positron',
                                     zoom_start=11)
        
        # 서울시 시군구 경계 지도 그리기
        def style_function(feature):
            return {
                'opacity': 0.7,
                'weight': 1,
                'color': 'black',
                'fillOpacity': 0,
                'dashArray': '5,5',
            }
        
        folium.GeoJson(seoul_sgg_geo,
                       style_function=style_function).add_to(starbucks_bubble)
        
        # 버블 추가 (위도, 경도 정보가 있다면 사용)
        # 여기서는 구별 중심점을 사용하는 예시
        for idx, row in starbucks_data.iterrows():
            # 구별 중심점 (실제로는 정확한 좌표 필요)
            lat = get_district_center_lat(row['시군구명'])
            lng = get_district_center_lng(row['시군구명'])
            count = row['스타벅스_매장수']
            
            if lat and lng and count > 0:
                folium.CircleMarker(
                    location=[lat, lng],
                    color='#FFFF00',
                    fill_color='red',
                    fill_opacity=0.7,
                    weight=1.5,
                    radius=count/2
                ).add_to(starbucks_bubble)
        
        # 저장
        starbucks_bubble.save('../../results/visualizations/starbucks_bubble.html')
        print("버블맵 생성 완료: starbucks_bubble.html")
        
    except Exception as e:
        print(f"버블맵 생성 중 오류: {e}")

def create_mean_bubble_map(starbucks_data):
    """
    평균 기준 버블맵 생성
    """
    try:
        # 서울시 시군구 행정 경계 지도 파일
        sgg_geojson_file_path = '../../src/starbucks_analysis/maps/seoul_sgg.geojson'
        seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))
        
        # 지도 생성
        starbucks_bubble = folium.Map(location=[37.573050, 126.979189],
                                     tiles='CartoDB positron',
                                     zoom_start=11)
        
        # 서울시 시군구 경계 지도 그리기
        def style_function(feature):
            return {
                'opacity': 0.7,
                'weight': 1,
                'color': 'black',
                'fillOpacity': 0,
                'dashArray': '5,5',
            }
        
        folium.GeoJson(seoul_sgg_geo,
                       style_function=style_function).add_to(starbucks_bubble)
        
        # 평균 계산
        starbucks_mean = starbucks_data['스타벅스_매장수'].mean()
        
        # 버블 추가
        for idx, row in starbucks_data.iterrows():
            lat = get_district_center_lat(row['시군구명'])
            lng = get_district_center_lng(row['시군구명'])
            count = row['스타벅스_매장수']
            
            if lat and lng and count > 0:
                # 평균보다 많으면 빨간색, 적으면 파란색
                if count > starbucks_mean:
                    fillColor = 'red'
                else:
                    fillColor = 'blue'
                
                folium.CircleMarker(
                    location=[lat, lng],
                    color='#FFFF00',
                    fill_color=fillColor,
                    fill_opacity=0.7,
                    weight=1.5,
                    radius=count/2
                ).add_to(starbucks_bubble)
        
        # 저장
        starbucks_bubble.save('../../results/visualizations/starbucks_bubble_mean.html')
        print("평균 기준 버블맵 생성 완료: starbucks_bubble_mean.html")
        
    except Exception as e:
        print(f"평균 기준 버블맵 생성 중 오류: {e}")

def get_district_center_lat(district_name):
    """
    구별 중심점 위도 반환 (예시)
    """
    district_centers = {
        '강남구': 37.5172,
        '강동구': 37.5301,
        '강북구': 37.6396,
        '강서구': 37.5509,
        '관악구': 37.4784,
        '광진구': 37.5384,
        '구로구': 37.4954,
        '금천구': 37.4569,
        '노원구': 37.6552,
        '도봉구': 37.6688,
        '동대문구': 37.5744,
        '동작구': 37.5124,
        '마포구': 37.5637,
        '서대문구': 37.5791,
        '서초구': 37.4837,
        '성동구': 37.5636,
        '성북구': 37.5894,
        '송파구': 37.5145,
        '양천구': 37.5270,
        '영등포구': 37.5264,
        '용산구': 37.5384,
        '은평구': 37.6027,
        '종로구': 37.5735,
        '중구': 37.5640,
        '중랑구': 37.6060
    }
    return district_centers.get(district_name)

def get_district_center_lng(district_name):
    """
    구별 중심점 경도 반환 (예시)
    """
    district_centers = {
        '강남구': 127.0473,
        '강동구': 127.1238,
        '강북구': 127.0277,
        '강서구': 126.8495,
        '관악구': 126.9516,
        '광진구': 127.0822,
        '구로구': 126.8874,
        '금천구': 126.8956,
        '노원구': 127.0771,
        '도봉구': 127.0471,
        '동대문구': 127.0395,
        '동작구': 126.9393,
        '마포구': 126.9086,
        '서대문구': 126.9368,
        '서초구': 127.0324,
        '성동구': 127.0366,
        '성북구': 127.0167,
        '송파구': 127.1059,
        '양천구': 126.8565,
        '영등포구': 126.8890,
        '용산구': 126.9654,
        '은평구': 126.9291,
        '종로구': 126.9788,
        '중구': 126.9979,
        '중랑구': 127.0926
    }
    return district_centers.get(district_name)

if __name__ == "__main__":
    create_visualizations() 