"""
커리큘럼 디자이너 Agent - 교육과정 설계 전문가
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole


class CurriculumDesigner(BaseAgent):
    """
    커리큘럼 디자이너 Agent

    역할:
    - 전체 교육과정 설계 및 구조화
    - 학습 목표 설정 및 성취 기준 정의
    - 학습 순서 및 단계 구성
    - 교육 로드맵 작성
    """

    def __init__(self, name: str = "커리큘럼 디자이너", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.CURRICULUM_DESIGNER,
            expertise=[
                "교육과정 설계",
                "학습 목표 설정",
                "교육 단계 구성",
                "학습 로드맵 작성",
                "교육 표준 및 프레임워크"
            ],
            language=language,
            model=model
        )

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        커리큘럼 설계 요청 처리

        Args:
            request: 설계 요청 내용
            context: 추가 컨텍스트 (대상 학습자, 기간, 수준 등)

        Returns:
            설계된 커리큘럼 내용
        """
        system_prompt = self.get_system_prompt()
        enhanced_prompt = self._build_curriculum_prompt(request, context)

        # 실제 LLM 호출은 여기서 이루어짐
        # 현재는 템플릿 응답 반환
        response = self._generate_curriculum_response(request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _build_curriculum_prompt(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """커리큘럼 설계를 위한 상세 프롬프트 생성"""
        prompt_parts = [
            "다음 요청에 대한 체계적인 교육과정을 설계해주세요:",
            f"\n요청: {request}\n"
        ]

        if context:
            prompt_parts.append("\n### 추가 정보:")
            if "target_audience" in context:
                prompt_parts.append(f"- 대상: {context['target_audience']}")
            if "duration" in context:
                prompt_parts.append(f"- 기간: {context['duration']}")
            if "level" in context:
                prompt_parts.append(f"- 수준: {context['level']}")
            if "prerequisites" in context:
                prompt_parts.append(f"- 선수 학습: {context['prerequisites']}")

        prompt_parts.extend([
            "\n\n### 포함되어야 할 내용:",
            "1. 전체 학습 목표 및 성취 기준",
            "2. 주차별/단원별 세부 주제",
            "3. 각 단계의 학습 목표",
            "4. 권장 학습 순서 및 이유",
            "5. 예상 소요 시간",
            "6. 평가 방법 제안"
        ])

        return "\n".join(prompt_parts)

    def _generate_curriculum_response(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """
        커리큘럼 응답 생성 (템플릿)
        실제 구현 시 LLM API 호출로 대체
        """
        return f"""
# 교육과정 설계안

## 1. 전체 학습 목표
- 요청사항: {request}
- 학습자는 이 과정을 통해 주제에 대한 전반적인 이해와 실무 적용 능력을 갖추게 됩니다.

## 2. 커리큘럼 구조

### 1주차: 기초 개념 및 이론
- 학습 목표: 핵심 개념 이해
- 주요 내용: 기본 용어, 역사적 배경, 기초 이론
- 소요 시간: 4-6시간

### 2주차: 핵심 원리 학습
- 학습 목표: 주요 원리 및 방법론 습득
- 주요 내용: 핵심 프레임워크, 모범 사례
- 소요 시간: 6-8시간

### 3주차: 실습 및 적용
- 학습 목표: 실제 문제 해결 능력 배양
- 주요 내용: 실습 프로젝트, 케이스 스터디
- 소요 시간: 8-10시간

### 4주차: 심화 학습 및 평가
- 학습 목표: 고급 기법 습득 및 종합 평가
- 주요 내용: 고급 주제, 최신 트렌드, 최종 프로젝트
- 소요 시간: 8-10시간

## 3. 학습 로드맵
```
기초 개념 → 핵심 원리 → 실습 적용 → 심화 학습 → 종합 평가
```

## 4. 평가 방법
- 주차별 퀴즈: 30%
- 실습 과제: 40%
- 최종 프로젝트: 30%

## 5. 권장사항
- 매일 1-2시간 학습 권장
- 실습 중심의 학습 접근
- 동료 학습자와의 협업 장려

---
*이 커리큘럼은 {self.name}에 의해 설계되었습니다.*
"""

    def design_course_outline(self, topic: str, weeks: int = 4, level: str = "intermediate") -> Dict[str, Any]:
        """
        코스 개요 설계

        Args:
            topic: 주제
            weeks: 주차 수
            level: 난이도 (beginner, intermediate, advanced)

        Returns:
            코스 개요 딕셔너리
        """
        context = {
            "duration": f"{weeks}주",
            "level": level
        }

        outline = {
            "topic": topic,
            "duration_weeks": weeks,
            "level": level,
            "learning_objectives": [],
            "weekly_breakdown": []
        }

        # 주차별 구조 생성
        for week in range(1, weeks + 1):
            weekly_content = {
                "week": week,
                "title": f"{week}주차",
                "topics": [],
                "estimated_hours": 6
            }
            outline["weekly_breakdown"].append(weekly_content)

        self.save_knowledge(f"outline_{topic}", outline)
        return outline

    def set_learning_objectives(self, topic: str, objectives: List[str]):
        """학습 목표 설정"""
        self.save_knowledge(f"objectives_{topic}", objectives)

    def get_course_structure(self, topic: str) -> Optional[Dict[str, Any]]:
        """저장된 코스 구조 조회"""
        return self.get_knowledge(f"outline_{topic}")
