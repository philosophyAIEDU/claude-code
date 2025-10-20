"""
교수법 어드바이저 Agent - 교육 방법론 및 전략 전문가
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole


class PedagogyAdvisor(BaseAgent):
    """
    교수법 어드바이저 Agent

    역할:
    - 효과적인 교수 방법 제안
    - 학습 이론 기반 조언
    - 교육 전략 수립
    - 학습자 참여 방안 제시
    """

    def __init__(self, name: str = "교수법 어드바이저", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.PEDAGOGY_ADVISOR,
            expertise=[
                "교육학 이론",
                "교수법 및 학습법",
                "학습자 중심 교육",
                "교육 기술 활용",
                "교육 효과성 분석"
            ],
            language=language,
            model=model
        )
        self.pedagogical_approaches = [
            "constructivism",           # 구성주의
            "collaborative_learning",   # 협력 학습
            "problem_based_learning",   # 문제 기반 학습
            "flipped_classroom",        # 거꾸로 교실
            "project_based_learning",   # 프로젝트 기반 학습
            "inquiry_based_learning"    # 탐구 기반 학습
        ]

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        교수법 자문 요청 처리

        Args:
            request: 자문 요청 내용
            context: 추가 컨텍스트 (대상, 환경 등)

        Returns:
            교수법 조언
        """
        system_prompt = self.get_system_prompt()
        enhanced_prompt = self._build_pedagogy_prompt(request, context)

        response = self._generate_pedagogy_response(request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _build_pedagogy_prompt(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """교수법 조언을 위한 상세 프롬프트 생성"""
        prompt_parts = [
            "다음 교육 상황에 대한 교수법 조언을 제공해주세요:",
            f"\n상황: {request}\n"
        ]

        if context:
            prompt_parts.append("\n### 교육 환경:")
            if "learning_environment" in context:
                prompt_parts.append(f"- 환경: {context['learning_environment']}")
            if "class_size" in context:
                prompt_parts.append(f"- 학급 규모: {context['class_size']}")
            if "available_resources" in context:
                prompt_parts.append(f"- 가용 자원: {context['available_resources']}")
            if "challenges" in context:
                prompt_parts.append(f"- 도전 과제: {context['challenges']}")

        prompt_parts.extend([
            "\n\n### 제공할 조언:",
            "1. 적합한 교수법 및 이론적 근거",
            "2. 구체적인 실행 전략",
            "3. 학습자 참여 방안",
            "4. 평가 및 피드백 방법",
            "5. 예상 효과 및 주의사항"
        ])

        return "\n".join(prompt_parts)

    def _generate_pedagogy_response(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """
        교수법 조언 응답 생성 (템플릿)
        실제 구현 시 LLM API 호출로 대체
        """
        return f"""
# 교수법 자문: {request}

## 1. 상황 분석
요청하신 "{request}"에 대한 교육학적 분석입니다.

### 주요 고려사항
- 학습자 특성 및 수준
- 학습 목표 및 내용
- 교육 환경 및 제약
- 가용 시간 및 자원

## 2. 권장 교수법

### 주 접근법: 프로젝트 기반 학습 (PBL)
**선택 이유:**
- 실제적이고 의미 있는 학습 경험 제공
- 비판적 사고와 문제 해결 능력 향상
- 학습자의 능동적 참여 촉진
- 실무 적용 가능성 높음

**이론적 근거:**
- 구성주의 학습 이론
- 경험 학습 사이클 (Kolb)
- 사회적 구성주의 (Vygotsky)

## 3. 실행 전략

### 3.1 수업 설계
```
도입 (10분) → 탐구 (30분) → 협력 (40분) → 발표 (30분) → 성찰 (10분)
```

### 3.2 단계별 활동

**1단계: 문제 제시 및 동기 부여**
- 실제 사례 기반 문제 제시
- 학습자의 호기심 자극
- 학습 목표 명확화

**2단계: 탐구 및 자료 조사**
- 개별 또는 소그룹 탐구
- 다양한 자료 활용
- 비판적 분석

**3단계: 협력 학습**
- 그룹 토의 및 브레인스토밍
- 역할 분담 및 협업
- 해결방안 도출

**4단계: 결과 공유**
- 발표 및 시연
- 동료 피드백
- 교수자 피드백

**5단계: 성찰 및 정리**
- 학습 과정 돌아보기
- 핵심 개념 정리
- 적용 방안 논의

## 4. 학습자 참여 증진 방안

### 동기 부여 전략
- 실제 문제와 연결
- 학습자 선택권 부여
- 즉각적이고 구체적인 피드백
- 성공 경험 제공

### 참여 활동
- Think-Pair-Share
- Jigsaw 활동
- 갤러리 워크
- 디지털 도구 활용 (Mentimeter, Padlet 등)

## 5. 평가 및 피드백

### 형성 평가
- 진행 과정 중 지속적 관찰
- 체크리스트 활용
- 학습 일지 검토

### 총괄 평가
- 최종 산출물 평가
- 발표 및 시연 평가
- 동료 평가 포함

### 피드백 원칙
- 구체적이고 행동 지향적
- 강점과 개선점 균형
- 즉각적 제공
- 학습자 자기평가 장려

## 6. 예상 효과

### 긍정적 효과
✓ 깊이 있는 이해와 장기 기억
✓ 문제 해결 능력 향상
✓ 협력 및 의사소통 기술 발달
✓ 학습 동기 증진

### 주의사항
⚠ 시간 관리 필요
⚠ 명확한 가이드라인 제시 필수
⚠ 학습자 간 기여도 차이 관리
⚠ 충분한 스캐폴딩 제공

## 7. 보조 전략

### 차별화 교육
- 수준별 과제 제공
- 다양한 표현 방법 허용
- 개별 학습 속도 존중

### 기술 통합
- 협업 도구 (Google Docs, Notion)
- 시각화 도구 (Canva, Miro)
- 발표 도구 (Prezi, PowerPoint)

## 8. 실행 체크리스트

- [ ] 명확한 학습 목표 설정
- [ ] 적절한 문제/프로젝트 선정
- [ ] 필요한 자료 및 도구 준비
- [ ] 평가 기준 사전 공유
- [ ] 충분한 시간 배정
- [ ] 지속적인 모니터링 계획
- [ ] 피드백 시스템 구축

---
*이 교수법 조언은 {self.name}에 의해 제공되었습니다.*
"""

    def suggest_teaching_method(
        self,
        topic: str,
        learning_objectives: List[str],
        constraints: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        주제에 적합한 교수법 제안

        Args:
            topic: 교육 주제
            learning_objectives: 학습 목표 리스트
            constraints: 제약 조건 (시간, 인원, 자원 등)

        Returns:
            교수법 제안
        """
        context = {
            "topic": topic,
            "learning_objectives": learning_objectives,
            "constraints": constraints
        }
        return self.process_request(f"{topic}에 대한 효과적인 교수법", context)

    def create_lesson_plan(
        self,
        topic: str,
        duration: int,
        objectives: List[str]
    ) -> Dict[str, Any]:
        """
        수업 계획안 작성

        Args:
            topic: 주제
            duration: 수업 시간 (분)
            objectives: 학습 목표

        Returns:
            수업 계획안 딕셔너리
        """
        lesson_plan = {
            "topic": topic,
            "duration_minutes": duration,
            "objectives": objectives,
            "phases": [
                {
                    "name": "도입",
                    "duration": int(duration * 0.15),
                    "activities": ["동기 부여", "선수 학습 확인", "학습 목표 제시"]
                },
                {
                    "name": "전개",
                    "duration": int(duration * 0.65),
                    "activities": ["개념 설명", "예시 제시", "실습 활동"]
                },
                {
                    "name": "정리",
                    "duration": int(duration * 0.20),
                    "activities": ["핵심 내용 요약", "질의응답", "평가 및 성찰"]
                }
            ]
        }

        self.save_knowledge(f"lesson_plan_{topic}", lesson_plan)
        return lesson_plan

    def analyze_learning_effectiveness(
        self,
        method: str,
        results: Dict[str, Any]
    ) -> str:
        """
        교육 효과성 분석

        Args:
            method: 사용된 교수법
            results: 결과 데이터

        Returns:
            분석 결과
        """
        analysis = f"""
# 교육 효과성 분석

## 적용된 교수법
{method}

## 결과 분석
{results}

## 개선 제안
- 제안 1
- 제안 2
- 제안 3
"""
        return analysis
