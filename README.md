# 서울시 커피 체인점 분포 분석 프로젝트

## 📊 프로젝트 개요

이 프로젝트는 서울시 지역별 커피 체인점(스타벅스, 메가커피)의 분포를 분석하고, 다나와 사이트에서 상품 정보를 크롤링하는 데이터 분석 프로젝트입니다.

## 🎯 주요 분석 내용

### 1. 스타벅스 위치 분석
- 서울시 구별 스타벅스 매장 분포 분석
- 공공데이터를 활용한 인구, 사업체 통계와 연계 분석
- Folium을 활용한 지도 시각화 (Choropleth, Bubble Map)

### 2. 메가커피 분포 분석
- 메가커피 웹사이트 크롤링을 통한 서울시 매장 분포 분석
- 구별 매장 수 집계 및 시각화

### 3. 다나와 상품 크롤링
- 다나와 사이트에서 무선청소기 상품 정보 크롤링
- 상품명, 스펙, 가격 정보 수집

## 📁 프로젝트 구조

```
seoul-coffee-analysis/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── starbucks_analysis/
│   ├── mega_coffee_analysis/
│   └── danawa_crawling/
├── notebooks/
├── results/
│   ├── visualizations/
│   └── reports/
└── docs/
```

## 🛠️ 기술 스택

- **Python**: 데이터 분석 및 크롤링
- **Selenium**: 웹 크롤링
- **BeautifulSoup**: HTML 파싱
- **Pandas**: 데이터 처리 및 분석
- **Folium**: 지도 시각화
- **Matplotlib/Seaborn**: 데이터 시각화

## 📦 설치 및 실행

### 1. 저장소 클론
```bash
git clone https://github.com/your-username/seoul-coffee-analysis.git
cd seoul-coffee-analysis
```

### 2. 가상환경 생성 및 활성화
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 의존성 설치
```bash
pip install -r requirements.txt
```

### 4. 실행
```bash
# 스타벅스 분석
python src/starbucks_analysis/main.py

# 메가커피 분석
python src/mega_coffee_analysis/mega_cafe.py

# 다나와 크롤링
python src/danawa_crawling/1_Crawling.py
```

## 📊 주요 결과

### 스타벅스 분석 결과
- 서울시 구별 스타벅스 매장 분포 지도
- 인구 대비 매장 수 분석
- 사업체 수와의 상관관계 분석

### 메가커피 분석 결과
- 서울시 구별 메가커피 매장 분포
- 스타벅스와의 비교 분석

### 다나와 크롤링 결과
- 무선청소기 상품 정보 데이터셋
- 가격 및 스펙 분석

## 📈 시각화 결과

프로젝트에서 생성된 주요 시각화 파일들:
- `starbucks_choropleth.html`: 스타벅스 매장 분포 단계구분도
- `starbucks_bubble.html`: 스타벅스 매장 위치 버블맵
- `메가 분포.html`: 메가커피 매장 분포 지도

## 🤝 기여 방법

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 👨‍💻 작성자

- **오정우** - *초기 작업* - [GitHub](https://github.com/your-username)

## 🙏 감사의 말

- 서울열린데이터광장에서 제공하는 공공데이터
- 다나와, 메가커피 웹사이트

## 📞 문의

프로젝트에 대한 문의사항이 있으시면 이슈를 생성해 주세요. 