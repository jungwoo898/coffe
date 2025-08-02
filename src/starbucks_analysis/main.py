# -*- coding: utf-8 -*-
"""
스타벅스 위치 분석 메인 실행 파일
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from starbucks_analysis.data_organization import organize_public_data
from starbucks_analysis.location_analysis import analyze_starbucks_locations
from starbucks_analysis.visualization import create_visualizations

def main():
    """
    스타벅스 분석 메인 함수
    """
    print("스타벅스 위치 분석을 시작합니다...")
    
    # 1. 공공데이터 정리
    print("1. 공공데이터 정리 중...")
    organize_public_data()
    
    # 2. 위치 분석
    print("2. 스타벅스 위치 분석 중...")
    analyze_starbucks_locations()
    
    # 3. 시각화 생성
    print("3. 시각화 생성 중...")
    create_visualizations()
    
    print("스타벅스 분석이 완료되었습니다!")

if __name__ == "__main__":
    main() 