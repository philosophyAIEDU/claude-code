# 📚 Education Agent Team 사용 가이드

## 목차

1. [시작하기](#시작하기)
2. [Agent 상세 가이드](#agent-상세-가이드)
3. [실전 예제](#실전-예제)
4. [모범 사례](#모범-사례)
5. [문제 해결](#문제-해결)
6. [FAQ](#faq)

## 시작하기

### 기본 개념

Education Agent Team은 교육 자료 제작을 자동화하는 AI Agent 시스템입니다. 각 Agent는 특정 분야의 전문가 역할을 수행하며, 서로 협력하여 완전한 교육 과정을 생성합니다.

### 핵심 구성 요소

1. **BaseAgent**: 모든 Agent의 기본 클래스
2. **전문 Agent**: 5개의 특화된 Agent
3. **TeamCoordinator**: 팀 관리 Agent

## Agent 상세 가이드

### 1. 커리큘럼 디자이너

교육과정의 전체 구조를 설계합니다.

#### 주요 기능

```python
from agents import CurriculumDesigner

designer = CurriculumDesigner()

# 코스 개요 설계
outline = designer.design_course_outline(
    topic="데이터 사이언스",
    weeks=8,
    level="intermediate"
)

# 학습 목표 설정
designer.set_learning_objectives(
    topic="데이터 사이언스",
    objectives=[
        "통계의 기본 개념 이해",
        "Python으로 데이터 분석",
        "머신러닝 기초 습득"
    ]
)

# 저장된 구조 조회
structure = designer.get_course_structure("데이터 사이언스")
```

#### 사용 팁

- **명확한 주제**: 구체적이고 명확한 주제를 제공하세요
- **적절한 기간**: 내용의 깊이에 맞는 기간을 설정하세요
- **수준 설정**: 대상 학습자의 배경을 고려하세요

### 2. 콘텐츠 라이터

실제 교육 자료를 작성합니다.

#### 주요 기능

```python
from agents import ContentWriter

writer = ContentWriter()

# 강의 노트 작성
lecture = writer.write_lecture_notes(
    topic="확률과 통계",
    detail_level="detailed"  # brief, medium, detailed
)

# 튜토리얼 작성
tutorial = writer.write_tutorial(
    topic="Pandas 데이터 분석",
    steps=[
        "데이터 불러오기",
        "데이터 탐색",
        "데이터 정제",
        "분석 및 시각화"
    ]
)

# 예시 코드 작성
example = writer.create_example(
    concept="리스트 컴프리헨션",
    programming_language="python"
)

# 요약 작성
summary = writer.write_summary(
    content="긴 원본 내용...",
    length="short"  # short, medium, long
)
```

#### 콘텐츠 유형

- **lecture_notes**: 강의 노트
- **tutorial**: 단계별 튜토리얼
- **hands_on**: 실습 자료
- **reference**: 참고 자료
- **case_study**: 케이스 스터디

### 3. 평가 제작자

퀴즈, 시험, 과제를 제작합니다.

#### 주요 기능

```python
from agents import AssessmentCreator

creator = AssessmentCreator()

# 퀴즈 생성
quiz = creator.create_quiz(
    topic="Python 기초",
    num_questions=10,
    question_types=["multiple_choice", "short_answer"],
    difficulty="medium"
)

# 루브릭 생성
rubric = creator.create_rubric(
    assignment_name="웹 크롤링 프로젝트",
    criteria=[
        "기능 구현",
        "코드 품질",
        "에러 처리",
        "문서화"
    ],
    max_score=100
)

# 프로젝트 과제 생성
project = creator.create_project_assignment(
    topic="데이터 분석 프로젝트",
    duration="2주",
    requirements=[
        "데이터 수집 및 정제",
        "탐색적 데이터 분석",
        "시각화 및 인사이트 도출",
        "보고서 작성"
    ]
)
```

#### 문제 유형

- **multiple_choice**: 객관식
- **true_false**: 참/거짓
- **short_answer**: 단답형
- **essay**: 서술형
- **coding**: 코딩 문제
- **project**: 프로젝트

### 4. 교수법 어드바이저

효과적인 교수 방법을 제안합니다.

#### 주요 기능

```python
from agents import PedagogyAdvisor

advisor = PedagogyAdvisor()

# 교수법 제안
advice = advisor.suggest_teaching_method(
    topic="알고리즘",
    learning_objectives=[
        "알고리즘 개념 이해",
        "문제 해결 능력 향상",
        "코드 구현 능력"
    ],
    constraints={
        "duration": 120,  # 분
        "class_size": 25,
        "environment": "하이브리드"
    }
)

# 수업 계획안 작성
lesson_plan = advisor.create_lesson_plan(
    topic="정렬 알고리즘",
    duration=90,  # 분
    objectives=[
        "버블 정렬 이해",
        "퀵 정렬 구현"
    ]
)

# 교육 효과성 분석
analysis = advisor.analyze_learning_effectiveness(
    method="프로젝트 기반 학습",
    results={
        "completion_rate": 0.85,
        "average_score": 82,
        "satisfaction": 4.2
    }
)
```

#### 교수법 접근법

- **constructivism**: 구성주의
- **collaborative_learning**: 협력 학습
- **problem_based_learning**: 문제 기반 학습
- **flipped_classroom**: 거꾸로 교실
- **project_based_learning**: 프로젝트 기반 학습
- **inquiry_based_learning**: 탐구 기반 학습

### 5. 연구 어시스턴트

교육 관련 조사와 연구를 수행합니다.

#### 주요 기능

```python
from agents import ResearchAssistant

researcher = ResearchAssistant()

# 문헌 검토
review = researcher.conduct_literature_review(
    topic="코딩 교육",
    keywords=["프로그래밍 교육", "컴퓨팅 사고", "STEM"],
    time_period="최근 5년"
)

# 모범 사례 조사
best_practices = researcher.find_best_practices(
    topic="온라인 교육",
    criteria=["효과성", "확장성", "혁신성"]
)

# 트렌드 분석
trends = researcher.analyze_trends(
    area="AI 교육",
    timeframe="current"
)

# 학습 자료 수집
resources = researcher.gather_resources(
    topic="머신러닝",
    resource_types=["articles", "videos", "courses", "tools"]
)
```

## 실전 예제

### 예제 1: 완전한 교육 과정 생성

```python
from agents import TeamCoordinator

# 1. 코디네이터 초기화
coordinator = TeamCoordinator()

# 2. 과정 생성
course = coordinator.create_complete_course(
    topic="웹 개발 입문",
    duration_weeks=8,
    level="beginner",
    include_assessments=True
)

# 3. 결과 활용
print(f"주제: {course['topic']}")
print(f"주차 수: {course['duration_weeks']}")

# 커리큘럼 확인
curriculum = course['curriculum']
for week in curriculum['weekly_breakdown']:
    print(f"Week {week['week']}: {week['title']}")

# 콘텐츠 확인
for week_key, content in course['content'].items():
    print(f"\n{week_key}:")
    print(content[:200])  # 처음 200자

# 평가 확인
for assessment_key, assessment in course['assessments'].items():
    print(f"\n{assessment_key}: {assessment}")
```

### 예제 2: 맞춤형 학습 경로

```python
from agents import (
    ResearchAssistant,
    CurriculumDesigner,
    ContentWriter
)

# 1. 먼저 조사
researcher = ResearchAssistant()
research = researcher.conduct_literature_review(
    topic="React 프로그래밍",
    keywords=["React", "프론트엔드", "컴포넌트"],
    time_period="최근 3년"
)

# 2. 연구 기반 커리큘럼 설계
designer = CurriculumDesigner()
curriculum = designer.process_request(
    "React 프로그래밍 중급 과정",
    context={
        "target_audience": "JavaScript 경험자",
        "duration": "6주",
        "level": "intermediate",
        "research_findings": research
    }
)

# 3. 콘텐츠 작성
writer = ContentWriter()
week1_content = writer.write_tutorial(
    "React 컴포넌트와 Props",
    steps=[
        "함수형 컴포넌트 생성",
        "Props 전달하기",
        "Props 유효성 검사",
        "실습: 재사용 가능한 컴포넌트"
    ]
)
```

### 예제 3: 평가 중심 과정

```python
from agents import AssessmentCreator, PedagogyAdvisor

# 1. 역방향 설계: 평가부터 시작
creator = AssessmentCreator()

# 최종 평가 설계
final_assessment = creator.create_project_assignment(
    topic="풀스택 웹 애플리케이션",
    duration="3주",
    requirements=[
        "RESTful API 구현",
        "React 프론트엔드",
        "데이터베이스 설계",
        "배포 및 문서화"
    ]
)

# 2. 평가에 맞는 교수법 제안
advisor = PedagogyAdvisor()
pedagogy = advisor.suggest_teaching_method(
    topic="풀스택 개발",
    learning_objectives=[
        "백엔드 API 개발",
        "프론트엔드 구현",
        "전체 시스템 통합"
    ],
    constraints={
        "final_assessment": final_assessment,
        "duration": 720,  # 12주 * 60분
        "environment": "온라인"
    }
)
```

## 모범 사례

### 1. 효과적인 주제 설정

#### 좋은 예

```python
# ✅ 구체적이고 명확
course = coordinator.create_complete_course(
    topic="Python을 활용한 데이터 분석 입문",
    duration_weeks=6,
    level="beginner"
)
```

#### 나쁜 예

```python
# ❌ 너무 광범위하고 모호
course = coordinator.create_complete_course(
    topic="프로그래밍",  # 너무 광범위
    duration_weeks=4,
    level="beginner"
)
```

### 2. 적절한 컨텍스트 제공

```python
# ✅ 충분한 컨텍스트
designer.process_request(
    "머신러닝 기초",
    context={
        "target_audience": "통계 기초 지식이 있는 대학생",
        "duration": "8주",
        "level": "intermediate",
        "prerequisites": "Python 기초, 기초 통계",
        "learning_goals": "지도학습 알고리즘 이해 및 구현"
    }
)
```

### 3. Agent 간 협업 활용

```python
# ✅ Agent 간 정보 공유
coordinator = TeamCoordinator()

# 연구 결과를 다른 Agent와 공유
research_result = coordinator.team_members["research_assistant"].process_request(
    "온라인 교육 효과성"
)

# 연구 결과를 바탕으로 교수법 제안
pedagogy_advice = coordinator.team_members["pedagogy_advisor"].process_request(
    "온라인 교육 전략",
    context={"research": research_result}
)
```

## 문제 해결

### 일반적인 문제

#### 1. Agent가 예상과 다른 결과를 반환

**원인**: 불명확한 요청 또는 부족한 컨텍스트

**해결**:
```python
# 더 구체적인 요청과 충분한 컨텍스트 제공
result = agent.process_request(
    "명확하고 구체적인 요청",
    context={
        "target_audience": "구체적인 대상",
        "level": "명확한 수준",
        "additional_info": "추가 정보"
    }
)
```

#### 2. 생성된 콘텐츠의 품질

**원인**: 템플릿 기반 응답 사용 (실제 LLM 미연동)

**해결**:
- 현재 버전은 템플릿 기반
- 실제 LLM API 연동 후 품질 향상 예정
- `model` 파라미터로 모델 선택 가능

#### 3. 메모리 관리

**원인**: 대화 히스토리 누적

**해결**:
```python
# 주기적으로 히스토리 정리
agent.clear_history()

# 또는 새 인스턴스 생성
agent = ContentWriter()
```

## FAQ

### Q1: LLM API 키가 필요한가요?

**A**: 현재 버전(v1.0)은 템플릿 기반으로 API 키 없이 작동합니다. 향후 버전에서 실제 LLM API 연동 시 필요합니다.

### Q2: 한국어만 지원하나요?

**A**: 현재는 한국어가 기본이지만, `language` 파라미터로 다른 언어도 설정 가능합니다. v1.1에서 다국어 지원 예정입니다.

### Q3: 생성된 콘텐츠를 수정할 수 있나요?

**A**: 네, 생성된 모든 콘텐츠는 텍스트 형태이므로 자유롭게 수정 가능합니다.

### Q4: 커스텀 Agent를 만들 수 있나요?

**A**: 네, `BaseAgent`를 상속하여 자신만의 Agent를 만들 수 있습니다.

```python
from agents import BaseAgent, AgentRole

class MyCustomAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="나만의 Agent",
            role=AgentRole.CONTENT_WRITER,
            expertise=["특별 분야"]
        )

    def process_request(self, request, context=None):
        # 구현
        return "결과"
```

### Q5: 여러 과정을 동시에 생성할 수 있나요?

**A**: 네, 각 과정마다 별도의 `TeamCoordinator` 인스턴스를 사용하면 됩니다.

### Q6: 생성된 과정을 저장하려면?

**A**: JSON 형태로 저장하거나 데이터베이스에 저장할 수 있습니다.

```python
import json

# JSON으로 저장
with open('course.json', 'w', encoding='utf-8') as f:
    json.dump(course, f, ensure_ascii=False, indent=2)

# 불러오기
with open('course.json', 'r', encoding='utf-8') as f:
    loaded_course = json.load(f)
```

---

더 많은 정보는 [GitHub Repository](https://github.com/philosophyAIEDU/claude-code)를 참조하세요.
