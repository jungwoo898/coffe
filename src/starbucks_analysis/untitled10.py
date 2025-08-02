# -*- coding: utf-8 -*-
"""
Created on Wed Feb 19 14:32:40 2025

@author: Admin
"""

import pandas as pd
import folium
import json

seoul_sgg_stat = pd.read_excel('./starbucks_location/files/seoul_sgg_stat.xlsx', thousands = ',')

# 서울시 시군구 행정 경계 지도 파일
sgg_geojson_file_path = './starbucks_location/maps/seoul_sgg.geojson' #전세계 표준규격 모두다 이런 구조로 되어 있음

seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))

seoul_sgg_geo['features'][0]['properties']
'''
{'SIG_CD': '11320', #시드번호
 'SIG_KOR_NM': '도봉구', #한글이름
 'SIG_ENG_NM': 'Dobong-gu',
 'ESRI_PK': 0,
 'SHAPE_AREA': 0.00210990544544, #행정범위의 넓이
 'SHAPE_LEN': 0.239901251347}''' #행점범위의 길이

# folium 지도 생성
starbucks_bubble = folium.Map(location = [37.573050, 126.979189],
                              tiles = 'CartoDB positron',
                              zoom_start = 11) # 위성지도로 볼지 기본지도로 볼지 선택 해주는게 tiles 변수 간단하게 CartoDB라고만 써도 된다
starbucks_bubble.save('starbucks_bubble.html')

# 서울시 시군구 경계 지도 그리기
# folium.GeoJson(GeoJson 객체, style_function = 함수)
def style_function(feature):
    return {
            'opacity' : 0.7,
            'weight' : 1,
            'color': 'black',
            'fillOpacity':0,
            'dashArray': '5,5',
            }

folium.GeoJson(seoul_sgg_geo,
               style_function = style_function).add_to(starbucks_bubble)

starbucks_bubble.save('starbucks_bubble_bound.html')

starbucks_mean = seoul_sgg_stat['스타벅스_매장수'].mean()

for idx in seoul_sgg_stat.index:
    lat = seoul_sgg_stat.loc[idx, '위도']
    lng = seoul_sgg_stat.loc[idx, '경도']
    count = seoul_sgg_stat.loc[idx, '스타벅스_매장수']

    if count > starbucks_mean:
        fillColor = 'red'
    else:
        fillColor = 'blue'

    folium.CircleMarker(
        location=[lat, lng],
        color='#FFFF00', fill_color=fillColor, fill_opacity=0.7, weight=1.5, radius=count/2).add_to(starbucks_bubble)

starbucks_bubble.save('starbucks_bubble_mean.html')


### 서울시 시군구별 스타벅스 매장 수를 단계구분도로 시각화
sgg_geojson_file_path = './starbucks_location/maps/seoul_sgg.geojson'
seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))

starbucks_choropleth = folium.Map(location = [37.573050, 126.979189],
                              tiles = 'CartoDB dark_matter',
                              zoom_start = 11)

folium.Choropleth(geo_data=seoul_sgg_geo,
                  data = seoul_sgg_stat,
                  columns = ['시군구명', '스타벅스_매장수'],
                  fill_color = 'YlGn',
                  fill_opacity=0.7,
                  line_opacity = 0.5,
                  key_on='properties.SIG_KOR_NM').add_to(starbucks_choropleth)

starbucks_choropleth.save('starbucks_choropleth.html')
