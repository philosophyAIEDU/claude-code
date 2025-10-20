"""
평가 제작자 Agent - 시험, 퀴즈, 과제 제작 전문가
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole


class AssessmentCreator(BaseAgent):
    """
    평가 제작자 Agent

    역할:
    - 퀴즈 및 시험 문제 작성
    - 과제 및 프로젝트 설계
    - 평가 기준 및 루브릭 작성
    - 다양한 평가 도구 제작
    """

    def __init__(self, name: str = "평가 제작자", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.ASSESSMENT_CREATOR,
            expertise=[
                "퀴즈 및 시험 문제 작성",
                "프로젝트 과제 설계",
                "평가 루브릭 작성",
                "학습 평가 도구 개발",
                "다양한 문제 유형 제작"
            ],
            language=language,
            model=model
        )
        self.question_types = [
            "multiple_choice",    # 객관식
            "true_false",        # 참/거짓
            "short_answer",      # 단답형
            "essay",             # 서술형
            "coding",            # 코딩 문제
            "project"            # 프로젝트
        ]

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        평가 자료 제작 요청 처리

        Args:
            request: 제작 요청 내용
            context: 추가 컨텍스트 (문제 유형, 난이도 등)

        Returns:
            제작된 평가 자료
        """
        system_prompt = self.get_system_prompt()
        enhanced_prompt = self._build_assessment_prompt(request, context)

        response = self._generate_assessment_response(request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _build_assessment_prompt(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """평가 자료 제작을 위한 상세 프롬프트 생성"""
        prompt_parts = [
            "다음 주제에 대한 평가 자료를 제작해주세요:",
            f"\n주제: {request}\n"
        ]

        if context:
            prompt_parts.append("\n### 평가 요구사항:")
            if "question_type" in context:
                prompt_parts.append(f"- 문제 유형: {context['question_type']}")
            if "difficulty" in context:
                prompt_parts.append(f"- 난이도: {context['difficulty']}")
            if "count" in context:
                prompt_parts.append(f"- 문제 수: {context['count']}")
            if "learning_objectives" in context:
                prompt_parts.append(f"- 학습 목표: {context['learning_objectives']}")

        prompt_parts.extend([
            "\n\n### 제작 가이드라인:",
            "1. 학습 목표와 정렬된 문제",
            "2. 명확한 문제 지시사항",
            "3. 적절한 난이도 분포",
            "4. 정확한 정답 및 해설",
            "5. 평가 기준 (루브릭)"
        ])

        return "\n".join(prompt_parts)

    def _generate_assessment_response(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """
        평가 자료 응답 생성 (템플릿)
        실제 구현 시 LLM API 호출로 대체
        """
        return f"""
# {request} - 평가 자료

## 평가 개요
- 주제: {request}
- 평가 유형: 종합 평가
- 예상 소요 시간: 30-45분

## 평가 문제

### 문제 1: 객관식 (10점)
**질문:** {request}의 주요 특징은 무엇입니까?

a) 선택지 1
b) 선택지 2
c) 선택지 3
d) 선택지 4

**정답:** c) 선택지 3

**해설:** 선택지 3이 정답인 이유는...

---

### 문제 2: 단답형 (15점)
**질문:** {request}을/를 간단히 정의하고, 주요 구성 요소를 설명하시오.

**모범 답안:**
{request}은/는 ... 입니다. 주요 구성 요소는 다음과 같습니다:
1. 구성 요소 1
2. 구성 요소 2
3. 구성 요소 3

**채점 기준:**
- 정확한 정의 (5점)
- 구성 요소 설명 (10점)

---

### 문제 3: 서술형 (25점)
**질문:** {request}의 실제 적용 사례를 들고, 그 효과와 한계점을 논하시오.

**채점 루브릭:**

| 항목 | 우수 (20-25점) | 보통 (10-19점) | 미흡 (0-9점) |
|------|---------------|---------------|--------------|
| 사례 제시 | 구체적이고 적절한 사례 | 일반적인 사례 | 부적절하거나 없음 |
| 효과 분석 | 깊이 있는 분석 | 기본적인 분석 | 분석 부족 |
| 한계점 논의 | 비판적 사고 우수 | 기본적 논의 | 논의 부족 |

---

### 문제 4: 실습 과제 (50점)
**과제:** {request}을/를 활용한 미니 프로젝트를 수행하시오.

**요구사항:**
1. 요구사항 1
2. 요구사항 2
3. 요구사항 3

**제출물:**
- 프로젝트 파일
- 실행 방법 설명서
- 결과 분석 보고서

**평가 기준:**
- 기능 구현 (25점)
- 코드 품질 (15점)
- 문서화 (10점)

## 총점 안내
- 총 100점 만점
- 70점 이상: 우수
- 60-69점: 보통
- 60점 미만: 재학습 권장

## 참고사항
- 모든 답안은 명확하고 논리적으로 작성
- 코드 문제는 주석 포함 필수
- 시간 배분에 유의

---
*이 평가 자료는 {self.name}에 의해 제작되었습니다.*
"""

    def create_quiz(
        self,
        topic: str,
        num_questions: int = 10,
        question_types: Optional[List[str]] = None,
        difficulty: str = "medium"
    ) -> Dict[str, Any]:
        """
        퀴즈 생성

        Args:
            topic: 주제
            num_questions: 문제 수
            question_types: 문제 유형 리스트
            difficulty: 난이도 (easy, medium, hard)

        Returns:
            퀴즈 딕셔너리
        """
        if question_types is None:
            question_types = ["multiple_choice"]

        quiz = {
            "topic": topic,
            "num_questions": num_questions,
            "difficulty": difficulty,
            "questions": []
        }

        context = {
            "question_type": question_types,
            "difficulty": difficulty,
            "count": num_questions
        }

        # 문제 생성 로직
        for i in range(num_questions):
            question = {
                "number": i + 1,
                "type": question_types[i % len(question_types)],
                "points": 10,
                "question": f"{topic}에 대한 질문 {i + 1}",
                "answer": "정답"
            }
            quiz["questions"].append(question)

        self.save_knowledge(f"quiz_{topic}", quiz)
        return quiz

    def create_rubric(
        self,
        assignment_name: str,
        criteria: List[str],
        max_score: int = 100
    ) -> Dict[str, Any]:
        """
        평가 루브릭 생성

        Args:
            assignment_name: 과제명
            criteria: 평가 기준 리스트
            max_score: 최대 점수

        Returns:
            루브릭 딕셔너리
        """
        rubric = {
            "assignment": assignment_name,
            "max_score": max_score,
            "criteria": []
        }

        points_per_criterion = max_score // len(criteria)

        for criterion in criteria:
            rubric["criteria"].append({
                "name": criterion,
                "max_points": points_per_criterion,
                "levels": {
                    "excellent": points_per_criterion,
                    "good": int(points_per_criterion * 0.7),
                    "satisfactory": int(points_per_criterion * 0.5),
                    "needs_improvement": int(points_per_criterion * 0.3)
                }
            })

        self.save_knowledge(f"rubric_{assignment_name}", rubric)
        return rubric

    def create_project_assignment(
        self,
        topic: str,
        duration: str,
        requirements: List[str]
    ) -> str:
        """
        프로젝트 과제 생성

        Args:
            topic: 주제
            duration: 기간
            requirements: 요구사항 리스트

        Returns:
            프로젝트 과제 내용
        """
        context = {
            "question_type": "project",
            "duration": duration,
            "requirements": requirements
        }

        assignment = f"""
# 프로젝트 과제: {topic}

## 과제 개요
이 프로젝트는 {topic}에 대한 이해를 실제로 적용해보는 과제입니다.

## 프로젝트 기간
{duration}

## 요구사항
"""
        for i, req in enumerate(requirements, 1):
            assignment += f"{i}. {req}\n"

        assignment += """
## 제출물
1. 프로젝트 소스 코드
2. 실행 가이드
3. 프로젝트 보고서

## 평가 기준
- 요구사항 충족도: 40%
- 코드 품질: 30%
- 창의성: 20%
- 문서화: 10%
"""
        return assignment
