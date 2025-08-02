# -*- coding: utf-8 -*-
"""
스타벅스 위치 분석
"""

import pandas as pd
import numpy as np

def analyze_starbucks_locations():
    """
    스타벅스 위치 데이터를 분석하는 함수
    """
    print("스타벅스 위치 분석을 시작합니다...")
    
    # 데이터 로드
    starbucks_df = pd.read_excel('../../data/processed/seoul_starbucks_list.xlsx')
    pop_df = pd.read_excel('../../data/processed/sgg_pop.xlsx')
    biz_df = pd.read_excel('../../data/processed/sgg_biz.xlsx')
    
    # 1. 구별 스타벅스 매장 수 계산
    starbucks_count = calculate_starbucks_count(starbucks_df)
    
    # 2. 인구 대비 매장 수 분석
    population_analysis(starbucks_count, pop_df)
    
    # 3. 사업체 수와의 상관관계 분석
    business_correlation_analysis(starbucks_count, biz_df)
    
    # 4. 통합 분석 결과 저장
    save_analysis_results(starbucks_count, pop_df, biz_df)
    
    print("스타벅스 위치 분석이 완료되었습니다.")

def calculate_starbucks_count(starbucks_df):
    """
    구별 스타벅스 매장 수 계산
    """
    # 시군구명별 매장 수 계산
    starbucks_count = starbucks_df['시군구명'].value_counts().reset_index()
    starbucks_count.columns = ['시군구명', '스타벅스_매장수']
    
    print("\n구별 스타벅스 매장 수:")
    print(starbucks_count)
    
    return starbucks_count

def population_analysis(starbucks_count, pop_df):
    """
    인구 대비 매장 수 분석
    """
    # 데이터 병합
    merged_df = starbucks_count.merge(pop_df, on='시군구명', how='outer')
    merged_df = merged_df.fillna(0)
    
    # 인구 대비 매장 수 계산
    merged_df['인구대비_매장수'] = merged_df['스타벅스_매장수'] / merged_df['주민등록인구'] * 10000
    
    print("\n인구 대비 스타벅스 매장 수 (1만명당):")
    print(merged_df[['시군구명', '스타벅스_매장수', '주민등록인구', '인구대비_매장수']].sort_values('인구대비_매장수', ascending=False))
    
    return merged_df

def business_correlation_analysis(starbucks_count, biz_df):
    """
    사업체 수와의 상관관계 분석
    """
    # 데이터 병합
    merged_df = starbucks_count.merge(biz_df, on='시군구명', how='outer')
    merged_df = merged_df.fillna(0)
    
    # 상관계수 계산
    correlation = merged_df['스타벅스_매장수'].corr(merged_df['사업체수'])
    print(f"\n스타벅스 매장 수와 사업체 수의 상관계수: {correlation:.3f}")
    
    # 사업체 대비 매장 수 계산
    merged_df['사업체대비_매장수'] = merged_df['스타벅스_매장수'] / merged_df['사업체수'] * 100
    
    print("\n사업체 대비 스타벅스 매장 수 (100개 사업체당):")
    print(merged_df[['시군구명', '스타벅스_매장수', '사업체수', '사업체대비_매장수']].sort_values('사업체대비_매장수', ascending=False))
    
    return merged_df

def save_analysis_results(starbucks_count, pop_df, biz_df):
    """
    분석 결과 저장
    """
    # 모든 데이터 병합
    final_df = starbucks_count.merge(pop_df, on='시군구명', how='outer')
    final_df = final_df.merge(biz_df, on='시군구명', how='outer')
    final_df = final_df.fillna(0)
    
    # 추가 지표 계산
    final_df['인구대비_매장수'] = final_df['스타벅스_매장수'] / final_df['주민등록인구'] * 10000
    final_df['사업체대비_매장수'] = final_df['스타벅스_매장수'] / final_df['사업체수'] * 100
    
    # 결과 저장
    final_df.to_excel('../../data/processed/starbucks_analysis_results.xlsx', index=False)
    
    print("\n분석 결과가 'starbucks_analysis_results.xlsx'에 저장되었습니다.")

if __name__ == "__main__":
    analyze_starbucks_locations() 