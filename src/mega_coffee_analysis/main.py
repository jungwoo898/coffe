# -*- coding: utf-8 -*-
"""
메가커피 분포 분석 메인 실행 파일
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mega_coffee_analysis.mega_cafe import analyze_mega_coffee

def main():
    """
    메가커피 분석 메인 함수
    """
    print("메가커피 분포 분석을 시작합니다...")
    
    # 메가커피 분석 실행
    analyze_mega_coffee()
    
    print("메가커피 분석이 완료되었습니다!")

if __name__ == "__main__":
    main() 