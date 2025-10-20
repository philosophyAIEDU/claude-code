"""
콘텐츠 라이터 Agent - 교육 자료 작성 전문가
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole


class ContentWriter(BaseAgent):
    """
    콘텐츠 라이터 Agent

    역할:
    - 교육 콘텐츠 작성 (강의 자료, 실습 자료 등)
    - 설명 및 예시 작성
    - 다양한 형식의 교육 자료 제작
    - 학습자 수준에 맞는 내용 작성
    """

    def __init__(self, name: str = "콘텐츠 라이터", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.CONTENT_WRITER,
            expertise=[
                "교육 콘텐츠 작성",
                "기술 문서 작성",
                "예시 및 샘플 코드 작성",
                "학습 자료 제작",
                "다양한 형식 지원"
            ],
            language=language,
            model=model
        )
        self.content_types = [
            "lecture_notes",      # 강의 노트
            "tutorial",           # 튜토리얼
            "hands_on",          # 실습 자료
            "reference",         # 참고 자료
            "summary",           # 요약
            "case_study"         # 케이스 스터디
        ]

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        콘텐츠 작성 요청 처리

        Args:
            request: 작성 요청 내용
            context: 추가 컨텍스트 (콘텐츠 유형, 대상 등)

        Returns:
            작성된 콘텐츠
        """
        system_prompt = self.get_system_prompt()
        enhanced_prompt = self._build_content_prompt(request, context)

        response = self._generate_content_response(request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _build_content_prompt(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """콘텐츠 작성을 위한 상세 프롬프트 생성"""
        prompt_parts = [
            "다음 주제에 대한 교육 콘텐츠를 작성해주세요:",
            f"\n주제: {request}\n"
        ]

        if context:
            prompt_parts.append("\n### 콘텐츠 요구사항:")
            if "content_type" in context:
                prompt_parts.append(f"- 유형: {context['content_type']}")
            if "target_audience" in context:
                prompt_parts.append(f"- 대상: {context['target_audience']}")
            if "length" in context:
                prompt_parts.append(f"- 분량: {context['length']}")
            if "style" in context:
                prompt_parts.append(f"- 스타일: {context['style']}")

        prompt_parts.extend([
            "\n\n### 작성 가이드라인:",
            "1. 명확하고 이해하기 쉬운 설명",
            "2. 구체적인 예시 포함",
            "3. 단계별 설명 (필요시)",
            "4. 시각적 요소 제안 (다이어그램, 차트 등)",
            "5. 실습 가능한 예제 (해당되는 경우)"
        ])

        return "\n".join(prompt_parts)

    def _generate_content_response(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """
        콘텐츠 응답 생성 (템플릿)
        실제 구현 시 LLM API 호출로 대체
        """
        content_type = context.get("content_type", "lecture_notes") if context else "lecture_notes"

        return f"""
# {request}

## 개요
이 자료는 {request}에 대한 포괄적인 학습 내용을 다룹니다.

## 학습 목표
이 섹션을 완료하면 다음을 할 수 있습니다:
- 핵심 개념을 이해하고 설명할 수 있습니다
- 실제 상황에 적용할 수 있습니다
- 관련 도구와 기법을 활용할 수 있습니다

## 주요 내용

### 1. 기본 개념
{request}의 기초가 되는 핵심 개념들을 살펴봅니다.

**핵심 용어:**
- 용어 1: 설명
- 용어 2: 설명
- 용어 3: 설명

### 2. 상세 설명
개념을 더 깊이 있게 탐구합니다.

**예시:**
```
여기에 구체적인 예시나 코드가 들어갑니다
```

### 3. 실습 예제
직접 따라해볼 수 있는 예제입니다.

**단계별 가이드:**
1. 첫 번째 단계
2. 두 번째 단계
3. 세 번째 단계

### 4. 실전 적용
실제 프로젝트나 업무에 어떻게 적용할 수 있는지 살펴봅니다.

**활용 사례:**
- 사례 1: 설명
- 사례 2: 설명

## 요약
- 핵심 포인트 1
- 핵심 포인트 2
- 핵심 포인트 3

## 추가 학습 자료
- 참고 자료 1
- 참고 자료 2
- 온라인 리소스

## 연습 문제
1. 질문 1
2. 질문 2
3. 질문 3

---
*이 콘텐츠는 {self.name}에 의해 작성되었습니다.*
"""

    def write_lecture_notes(self, topic: str, detail_level: str = "medium") -> str:
        """
        강의 노트 작성

        Args:
            topic: 주제
            detail_level: 상세 수준 (brief, medium, detailed)

        Returns:
            강의 노트 내용
        """
        context = {
            "content_type": "lecture_notes",
            "length": detail_level
        }
        return self.process_request(topic, context)

    def write_tutorial(self, topic: str, steps: Optional[List[str]] = None) -> str:
        """
        튜토리얼 작성

        Args:
            topic: 주제
            steps: 단계별 내용 (선택사항)

        Returns:
            튜토리얼 내용
        """
        context = {
            "content_type": "tutorial",
            "steps": steps
        }
        return self.process_request(topic, context)

    def create_example(self, concept: str, programming_language: Optional[str] = None) -> str:
        """
        예시 코드 및 설명 작성

        Args:
            concept: 개념
            programming_language: 프로그래밍 언어 (선택사항)

        Returns:
            예시 내용
        """
        context = {
            "content_type": "example",
            "language": programming_language
        }

        example = f"""
## {concept} 예시

### 설명
{concept}에 대한 실용적인 예시입니다.

### 코드
```{programming_language or ''}
# 여기에 예시 코드가 들어갑니다
```

### 설명
위 코드는 다음과 같이 동작합니다:
1. 단계 1 설명
2. 단계 2 설명
3. 단계 3 설명

### 실행 결과
```
예상 출력 결과
```
"""
        return example

    def write_summary(self, content: str, length: str = "short") -> str:
        """
        내용 요약

        Args:
            content: 원본 내용
            length: 요약 길이 (short, medium, long)

        Returns:
            요약된 내용
        """
        context = {
            "content_type": "summary",
            "length": length,
            "original_content": content
        }
        return self.process_request("요약 작성", context)
