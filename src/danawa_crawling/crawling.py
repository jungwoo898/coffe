# -*- coding: utf-8 -*-
"""
다나와 상품 크롤링
"""

from selenium import webdriver
from bs4 import BeautifulSoup
import pandas as pd
import time

def crawl_products():
    """
    다나와에서 상품 정보를 크롤링하는 함수
    """
    keyword = '무선청소기'
    total_page = 10
    
    print(f"'{keyword}' 상품 정보를 크롤링합니다...")
    
    # 크롤링 결과를 저장할 리스트
    all_products = []
    
    # 여러 페이지에 걸쳐 크롤링
    for page in range(1, total_page + 1):
        print(f"페이지 {page}/{total_page} 크롤링 중...")
        
        # 다나와 검색 페이지 접속
        driver = webdriver.Chrome()
        url = f"http://search.danawa.com/dsearch.php?query={keyword}&tab=main&page={page}"
        driver.get(url)
        
        # 페이지 로딩 대기
        time.sleep(3)
        
        # 웹 페이지의 HTML 정보 가져오기
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        # 상품 정보 추출
        products = extract_product_info(soup)
        all_products.extend(products)
        
        driver.quit()
        
        # 서버 부하 방지를 위한 대기
        time.sleep(2)
    
    # 결과를 데이터프레임으로 변환
    df = pd.DataFrame(all_products)
    
    # 엑셀로 저장
    df.to_excel('../../data/processed/danawa_crawling_result.xlsx', index=False)
    
    print(f"총 {len(all_products)}개의 상품 정보를 수집했습니다.")
    print("크롤링 결과가 'danawa_crawling_result.xlsx'에 저장되었습니다.")

def extract_product_info(soup):
    """
    HTML에서 상품 정보를 추출하는 함수
    """
    products = []
    
    # 상품 정보 태그 찾기 (실제 선택자는 다나와 사이트에 맞게 수정 필요)
    product_elements = soup.find_all('div', class_='product_item')
    
    for element in product_elements:
        try:
            # 상품명 추출
            name = element.find('p', class_='prod_name').text.strip()
            
            # 가격 추출
            price_element = element.find('p', class_='price')
            price = price_element.text.strip() if price_element else "가격 정보 없음"
            
            # 스펙 정보 추출
            spec_element = element.find('div', class_='spec')
            spec = spec_element.text.strip() if spec_element else "스펙 정보 없음"
            
            products.append({
                '상품명': name,
                '가격': price,
                '스펙': spec
            })
            
        except Exception as e:
            print(f"상품 정보 추출 중 오류: {e}")
            continue
    
    return products

if __name__ == "__main__":
    crawl_products() 