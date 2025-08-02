# -*- coding: utf-8 -*-
"""
다나와 크롤링 데이터 전처리
"""

import pandas as pd
import re

def preprocess_data():
    """
    크롤링된 데이터를 전처리하는 함수
    """
    print("다나와 크롤링 데이터 전처리를 시작합니다...")
    
    # 크롤링 결과 파일 읽기
    df = pd.read_excel('../../data/processed/danawa_crawling_result.xlsx')
    
    # 1. 결측값 처리
    df = handle_missing_values(df)
    
    # 2. 가격 데이터 정리
    df = clean_price_data(df)
    
    # 3. 스펙 데이터 정리
    df = clean_spec_data(df)
    
    # 4. 중복 제거
    df = remove_duplicates(df)
    
    # 전처리된 데이터 저장
    df.to_excel('../../data/processed/danawa_preprocessed.xlsx', index=False)
    
    print("데이터 전처리가 완료되었습니다.")
    print(f"전처리된 데이터: {len(df)}개 상품")

def handle_missing_values(df):
    """
    결측값 처리
    """
    # 결측값 확인
    print("결측값 확인:")
    print(df.isnull().sum())
    
    # 상품명이 없는 경우 제거
    df = df.dropna(subset=['상품명'])
    
    # 가격이 없는 경우 '가격 정보 없음'으로 설정
    df['가격'] = df['가격'].fillna('가격 정보 없음')
    
    # 스펙이 없는 경우 '스펙 정보 없음'으로 설정
    df['스펙'] = df['스펙'].fillna('스펙 정보 없음')
    
    return df

def clean_price_data(df):
    """
    가격 데이터 정리
    """
    def extract_price(price_str):
        if pd.isna(price_str) or price_str == '가격 정보 없음':
            return None
        
        # 숫자만 추출
        numbers = re.findall(r'\d+', str(price_str))
        if numbers:
            return int(numbers[0])
        return None
    
    # 가격에서 숫자만 추출
    df['가격_숫자'] = df['가격'].apply(extract_price)
    
    return df

def clean_spec_data(df):
    """
    스펙 데이터 정리
    """
    def clean_spec_text(spec_str):
        if pd.isna(spec_str) or spec_str == '스펙 정보 없음':
            return spec_str
        
        # 불필요한 문자 제거
        cleaned = re.sub(r'[^\w\s가-힣]', ' ', str(spec_str))
        # 연속된 공백 제거
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        return cleaned
    
    # 스펙 텍스트 정리
    df['스펙_정리'] = df['스펙'].apply(clean_spec_text)
    
    return df

def remove_duplicates(df):
    """
    중복 제거
    """
    # 상품명 기준으로 중복 제거
    df = df.drop_duplicates(subset=['상품명'])
    
    print(f"중복 제거 후: {len(df)}개 상품")
    
    return df

if __name__ == "__main__":
    preprocess_data() 