# -*- coding: utf-8 -*-
"""
다나와 상품 크롤링 메인 실행 파일
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from danawa_crawling.crawling import crawl_products
from danawa_crawling.preprocessing import preprocess_data
from danawa_crawling.analysis import analyze_products

def main():
    """
    다나와 크롤링 메인 함수
    """
    print("다나와 상품 크롤링을 시작합니다...")
    
    # 1. 상품 정보 크롤링
    print("1. 상품 정보 크롤링 중...")
    crawl_products()
    
    # 2. 데이터 전처리
    print("2. 데이터 전처리 중...")
    preprocess_data()
    
    # 3. 상품 분석
    print("3. 상품 분석 중...")
    analyze_products()
    
    print("다나와 크롤링이 완료되었습니다!")

if __name__ == "__main__":
    main() 