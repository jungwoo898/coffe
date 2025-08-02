# -*- coding: utf-8 -*-
"""
다나와 상품 분석
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_products():
    """
    크롤링된 상품 데이터를 분석하는 함수
    """
    print("다나와 상품 분석을 시작합니다...")
    
    # 전처리된 데이터 읽기
    df = pd.read_excel('../../data/processed/danawa_preprocessed.xlsx')
    
    # 1. 기본 통계 분석
    basic_statistics(df)
    
    # 2. 가격 분석
    price_analysis(df)
    
    # 3. 상품명 분석
    product_name_analysis(df)
    
    # 4. 스펙 분석
    spec_analysis(df)
    
    print("상품 분석이 완료되었습니다.")

def basic_statistics(df):
    """
    기본 통계 분석
    """
    print("\n=== 기본 통계 ===")
    print(f"총 상품 수: {len(df)}")
    print(f"가격 정보가 있는 상품: {len(df[df['가격_숫자'].notna()])}")
    print(f"스펙 정보가 있는 상품: {len(df[df['스펙'] != '스펙 정보 없음'])}")
    
    # 가격 통계
    if df['가격_숫자'].notna().any():
        price_stats = df['가격_숫자'].describe()
        print("\n가격 통계:")
        print(price_stats)

def price_analysis(df):
    """
    가격 분석
    """
    print("\n=== 가격 분석 ===")
    
    # 가격이 있는 데이터만 필터링
    price_df = df[df['가격_숫자'].notna()].copy()
    
    if len(price_df) > 0:
        # 가격 분포 히스토그램
        plt.figure(figsize=(10, 6))
        plt.hist(price_df['가격_숫자'], bins=20, edgecolor='black')
        plt.title('무선청소기 가격 분포')
        plt.xlabel('가격 (원)')
        plt.ylabel('상품 수')
        plt.savefig('../../results/visualizations/price_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # 상위 10개 상품 (가격 기준)
        top_expensive = price_df.nlargest(10, '가격_숫자')[['상품명', '가격_숫자']]
        print("\n가장 비싼 상품 Top 10:")
        print(top_expensive)
        
        # 하위 10개 상품 (가격 기준)
        top_cheap = price_df.nsmallest(10, '가격_숫자')[['상품명', '가격_숫자']]
        print("\n가장 저렴한 상품 Top 10:")
        print(top_cheap)

def product_name_analysis(df):
    """
    상품명 분석
    """
    print("\n=== 상품명 분석 ===")
    
    # 상품명에서 브랜드 추출 (간단한 예시)
    def extract_brand(name):
        common_brands = ['삼성', 'LG', '다이슨', '필립스', '샤오미', '에어비', '코드웨이']
        for brand in common_brands:
            if brand in name:
                return brand
        return '기타'
    
    df['브랜드'] = df['상품명'].apply(extract_brand)
    
    # 브랜드별 상품 수
    brand_counts = df['브랜드'].value_counts()
    print("\n브랜드별 상품 수:")
    print(brand_counts)
    
    # 브랜드별 평균 가격
    if df['가격_숫자'].notna().any():
        brand_price = df.groupby('브랜드')['가격_숫자'].mean().sort_values(ascending=False)
        print("\n브랜드별 평균 가격:")
        print(brand_price)

def spec_analysis(df):
    """
    스펙 분석
    """
    print("\n=== 스펙 분석 ===")
    
    # 스펙 정보가 있는 상품만 필터링
    spec_df = df[df['스펙'] != '스펙 정보 없음'].copy()
    
    if len(spec_df) > 0:
        # 스펙에서 주요 키워드 추출
        spec_text = ' '.join(spec_df['스펙_정리'].astype(str))
        
        # 간단한 키워드 분석 (실제로는 더 정교한 분석 필요)
        keywords = ['배터리', '청소', '무선', '필터', '모터', '소음']
        
        print("\n스펙 키워드 분석:")
        for keyword in keywords:
            count = spec_text.count(keyword)
            print(f"{keyword}: {count}회")

if __name__ == "__main__":
    analyze_products() 