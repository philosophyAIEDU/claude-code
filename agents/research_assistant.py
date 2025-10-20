"""
연구 어시스턴트 Agent - 교육 관련 조사 및 연구 전문가
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole


class ResearchAssistant(BaseAgent):
    """
    연구 어시스턴트 Agent

    역할:
    - 교육 관련 자료 조사
    - 최신 트렌드 및 연구 동향 파악
    - 참고 자료 수집 및 정리
    - 근거 기반 교육 방법 제시
    """

    def __init__(self, name: str = "연구 어시스턴트", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.RESEARCH_ASSISTANT,
            expertise=[
                "교육 연구 방법론",
                "문헌 조사 및 분석",
                "최신 교육 트렌드",
                "근거 기반 교육",
                "데이터 분석 및 해석"
            ],
            language=language,
            model=model
        )
        self.research_areas = [
            "educational_technology",   # 교육 공학
            "learning_sciences",        # 학습 과학
            "curriculum_development",   # 교육과정 개발
            "assessment_methods",       # 평가 방법
            "pedagogical_innovation"    # 교육 혁신
        ]

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        연구 조사 요청 처리

        Args:
            request: 조사 요청 내용
            context: 추가 컨텍스트 (조사 범위, 깊이 등)

        Returns:
            조사 결과
        """
        system_prompt = self.get_system_prompt()
        enhanced_prompt = self._build_research_prompt(request, context)

        response = self._generate_research_response(request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _build_research_prompt(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """연구 조사를 위한 상세 프롬프트 생성"""
        prompt_parts = [
            "다음 주제에 대한 교육 관련 조사를 수행해주세요:",
            f"\n주제: {request}\n"
        ]

        if context:
            prompt_parts.append("\n### 조사 범위:")
            if "depth" in context:
                prompt_parts.append(f"- 조사 깊이: {context['depth']}")
            if "focus_areas" in context:
                prompt_parts.append(f"- 중점 영역: {context['focus_areas']}")
            if "time_period" in context:
                prompt_parts.append(f"- 기간: {context['time_period']}")
            if "sources" in context:
                prompt_parts.append(f"- 참고 자료 유형: {context['sources']}")

        prompt_parts.extend([
            "\n\n### 조사 내용:",
            "1. 핵심 개념 및 정의",
            "2. 최신 연구 동향",
            "3. 모범 사례 및 적용 사례",
            "4. 주요 학자 및 이론",
            "5. 참고 문헌 및 자료"
        ])

        return "\n".join(prompt_parts)

    def _generate_research_response(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """
        연구 조사 응답 생성 (템플릿)
        실제 구현 시 LLM API 호출로 대체
        """
        return f"""
# 교육 연구 조사: {request}

## 1. 연구 개요

### 조사 목적
{request}에 대한 포괄적인 교육 연구 자료를 수집하고 분석하여,
교육 현장에 적용 가능한 인사이트를 도출합니다.

### 조사 방법
- 문헌 검토 (Literature Review)
- 최신 연구 논문 분석
- 모범 사례 조사
- 전문가 의견 종합

## 2. 핵심 개념 및 정의

### {request}의 정의
{request}은/는 교육 분야에서 [정의]...를 의미합니다.

### 관련 개념
- **개념 1**: 설명
- **개념 2**: 설명
- **개념 3**: 설명

## 3. 이론적 배경

### 주요 이론
1. **이론 A** (학자명, 연도)
   - 핵심 내용
   - 교육적 시사점

2. **이론 B** (학자명, 연도)
   - 핵심 내용
   - 교육적 시사점

### 발전 과정
```
초기 개념 (연도) → 발전 단계 (연도) → 현재 (연도)
```

## 4. 최신 연구 동향

### 주요 연구 영역

#### 4.1 영역 1: [제목]
- **연구 초점**: 설명
- **주요 발견**: 핵심 결과
- **교육적 함의**: 실제 적용 방안

#### 4.2 영역 2: [제목]
- **연구 초점**: 설명
- **주요 발견**: 핵심 결과
- **교육적 함의**: 실제 적용 방안

### 신흥 트렌드
- 트렌드 1: 설명
- 트렌드 2: 설명
- 트렌드 3: 설명

## 5. 모범 사례 및 적용 사례

### 사례 1: [기관/프로그램명]
**배경:**
- 실행 기관:
- 대상:
- 기간:

**실행 내용:**
- 주요 전략
- 사용된 방법
- 적용 도구

**결과:**
- 정량적 성과
- 정성적 성과

**교훈:**
- 성공 요인
- 주의사항

### 사례 2: [기관/프로그램명]
[위와 동일한 구조]

## 6. 주요 학자 및 기여

### 영향력 있는 연구자
1. **학자 A**
   - 주요 기여:
   - 대표 저서/논문:

2. **학자 B**
   - 주요 기여:
   - 대표 저서/논문:

## 7. 실무 적용 가이드

### 교육 현장 적용 방안
1. **단계 1**: 준비 단계
   - 필요 자원
   - 사전 고려사항

2. **단계 2**: 실행 단계
   - 구체적 방법
   - 예상 도전과제

3. **단계 3**: 평가 및 개선
   - 평가 지표
   - 개선 방향

### 성공을 위한 핵심 요소
✓ 요소 1
✓ 요소 2
✓ 요소 3

## 8. 연구 갭 및 향후 방향

### 현재 연구의 한계
- 한계점 1
- 한계점 2

### 향후 연구 필요 영역
- 연구 주제 1
- 연구 주제 2
- 연구 주제 3

## 9. 참고 문헌

### 핵심 논문
1. 저자 (연도). "논문 제목". *저널명*, 권(호), 페이지.
2. 저자 (연도). "논문 제목". *저널명*, 권(호), 페이지.

### 추천 도서
1. 저자 (연도). *책 제목*. 출판사.
2. 저자 (연도). *책 제목*. 출판사.

### 온라인 자료
1. [웹사이트명] - URL
2. [온라인 코스명] - URL

### 추가 자료
- 관련 학회 및 저널
- 교육 데이터베이스
- 전문가 네트워크

## 10. 요약 및 제언

### 핵심 인사이트
- 인사이트 1
- 인사이트 2
- 인사이트 3

### 실무자를 위한 권장사항
1. 권장사항 1
2. 권장사항 2
3. 권장사항 3

---
*이 연구 조사는 {self.name}에 의해 수행되었습니다.*
*조사 완료일: [날짜]*
"""

    def conduct_literature_review(
        self,
        topic: str,
        keywords: List[str],
        time_period: str = "recent 5 years"
    ) -> Dict[str, Any]:
        """
        문헌 검토 수행

        Args:
            topic: 주제
            keywords: 검색 키워드 리스트
            time_period: 조사 기간

        Returns:
            문헌 검토 결과 딕셔너리
        """
        review = {
            "topic": topic,
            "keywords": keywords,
            "time_period": time_period,
            "findings": [],
            "key_papers": [],
            "trends": [],
            "recommendations": []
        }

        context = {
            "keywords": keywords,
            "time_period": time_period,
            "depth": "comprehensive"
        }

        # 문헌 검토 수행
        result = self.process_request(topic, context)
        review["summary"] = result

        self.save_knowledge(f"review_{topic}", review)
        return review

    def find_best_practices(
        self,
        topic: str,
        criteria: Optional[List[str]] = None
    ) -> List[Dict[str, Any]]:
        """
        모범 사례 조사

        Args:
            topic: 주제
            criteria: 평가 기준

        Returns:
            모범 사례 리스트
        """
        if criteria is None:
            criteria = ["effectiveness", "scalability", "innovation"]

        best_practices = []

        # 실제 구현 시 외부 데이터 소스에서 가져옴
        for i in range(3):
            practice = {
                "title": f"{topic} 모범 사례 {i + 1}",
                "organization": f"기관 {i + 1}",
                "description": "사례 설명",
                "results": "성과",
                "lessons_learned": "교훈"
            }
            best_practices.append(practice)

        self.save_knowledge(f"best_practices_{topic}", best_practices)
        return best_practices

    def analyze_trends(
        self,
        area: str,
        timeframe: str = "current"
    ) -> str:
        """
        교육 트렌드 분석

        Args:
            area: 분석 영역
            timeframe: 시간 범위

        Returns:
            트렌드 분석 결과
        """
        context = {
            "focus_areas": [area],
            "time_period": timeframe,
            "depth": "trend_analysis"
        }

        analysis = f"""
# {area} 교육 트렌드 분석

## 현재 트렌드
1. 트렌드 1
2. 트렌드 2
3. 트렌드 3

## 신흥 기술 및 방법론
- AI 활용 교육
- 개인화 학습
- 하이브리드 학습

## 향후 전망
- 단기 (1-2년)
- 중기 (3-5년)
- 장기 (5년 이상)
"""
        return analysis

    def gather_resources(
        self,
        topic: str,
        resource_types: Optional[List[str]] = None
    ) -> Dict[str, List[str]]:
        """
        학습 자료 수집

        Args:
            topic: 주제
            resource_types: 자료 유형 리스트

        Returns:
            자료 딕셔너리
        """
        if resource_types is None:
            resource_types = ["articles", "videos", "courses", "tools"]

        resources = {
            "topic": topic,
            "articles": [
                "참고 문헌 1",
                "참고 문헌 2"
            ],
            "videos": [
                "강의 영상 1",
                "튜토리얼 영상 2"
            ],
            "courses": [
                "온라인 코스 1",
                "온라인 코스 2"
            ],
            "tools": [
                "교육 도구 1",
                "교육 도구 2"
            ],
            "books": [
                "추천 도서 1",
                "추천 도서 2"
            ]
        }

        self.save_knowledge(f"resources_{topic}", resources)
        return resources
