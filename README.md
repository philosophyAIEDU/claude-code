# 🎓 Education Agent Team

**나만의 교육 자료 제작 AI Agent 팀**

교육 콘텐츠 제작을 위한 전문 AI Agent 시스템입니다. 5개의 전문 Agent가 협력하여 완전한 교육 과정을 자동으로 생성합니다.

## 📋 목차

- [특징](#-특징)
- [Agent 소개](#-agent-소개)
- [설치 방법](#-설치-방법)
- [빠른 시작](#-빠른-시작)
- [사용 예제](#-사용-예제)
- [프로젝트 구조](#-프로젝트-구조)
- [API 문서](#-api-문서)
- [기여 방법](#-기여-방법)
- [라이선스](#-라이선스)

## ✨ 특징

- **5개의 전문 AI Agent**: 각각의 교육 분야 전문가
- **완전 자동화**: 주제만 입력하면 전체 교육 과정 생성
- **팀 협업 시스템**: Agent 간 자동 협력 및 조율
- **커스터마이징**: 난이도, 기간, 대상 등 자유롭게 설정
- **다양한 산출물**: 커리큘럼, 강의 자료, 퀴즈, 평가 기준 등
- **한국어 지원**: 완벽한 한국어 교육 자료 생성

## 🤖 Agent 소개

### 1. 커리큘럼 디자이너 (Curriculum Designer)
- **역할**: 전체 교육과정 설계 및 구조화
- **전문분야**:
  - 교육과정 설계
  - 학습 목표 설정
  - 교육 단계 구성
  - 학습 로드맵 작성

### 2. 콘텐츠 라이터 (Content Writer)
- **역할**: 교육 자료 작성
- **전문분야**:
  - 강의 노트 작성
  - 튜토리얼 제작
  - 실습 자료 작성
  - 예시 및 샘플 코드

### 3. 평가 제작자 (Assessment Creator)
- **역할**: 시험, 퀴즈, 과제 제작
- **전문분야**:
  - 객관식/주관식 문제 작성
  - 프로젝트 과제 설계
  - 평가 루브릭 작성
  - 다양한 평가 도구 개발

### 4. 교수법 어드바이저 (Pedagogy Advisor)
- **역할**: 효과적인 교수 방법 제안
- **전문분야**:
  - 교육학 이론 적용
  - 교수 전략 수립
  - 학습자 참여 방안
  - 교육 효과성 분석

### 5. 연구 어시스턴트 (Research Assistant)
- **역할**: 교육 관련 조사 및 연구
- **전문분야**:
  - 문헌 조사
  - 최신 트렌드 파악
  - 참고 자료 수집
  - 근거 기반 교육

### 6. 팀 코디네이터 (Team Coordinator)
- **역할**: 전체 팀 조율 및 관리
- **기능**:
  - Agent 간 작업 분배
  - 협업 촉진
  - 통합 프로젝트 관리
  - 품질 관리

## 🚀 설치 방법

### 1. 저장소 클론

```bash
git clone https://github.com/philosophyAIEDU/claude-code.git
cd claude-code
```

### 2. 가상환경 생성 (권장)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

```bash
# .env 파일 생성
cp .env.example .env

# .env 파일을 편집하여 API 키 입력
# OPENAI_API_KEY=your_api_key_here
# ANTHROPIC_API_KEY=your_api_key_here
```

## 🏃 빠른 시작

### 기본 사용법

```python
from agents import TeamCoordinator

# 팀 코디네이터 초기화
coordinator = TeamCoordinator()

# 완전한 교육 과정 생성
course = coordinator.create_complete_course(
    topic="파이썬 프로그래밍 기초",
    duration_weeks=4,
    level="beginner",
    include_assessments=True
)

# 결과 확인
print(f"과정: {course['topic']}")
print(f"기간: {course['duration_weeks']}주")
```

### 커스텀 과정 생성

```bash
python examples/custom_course.py
```

대화형 인터페이스를 통해 맞춤형 교육 과정을 생성할 수 있습니다.

## 📚 사용 예제

### 예제 1: 개별 Agent 사용

```python
from agents import CurriculumDesigner, ContentWriter

# 커리큘럼 설계
designer = CurriculumDesigner()
curriculum = designer.design_course_outline(
    topic="머신러닝 입문",
    weeks=8,
    level="intermediate"
)

# 콘텐츠 작성
writer = ContentWriter()
lecture = writer.write_lecture_notes(
    "선형 회귀",
    detail_level="detailed"
)
```

### 예제 2: 팀 협업

```python
from agents import TeamCoordinator

coordinator = TeamCoordinator()

# 여러 Agent가 협력하는 작업
results = coordinator.assign_collaborative_task(
    task_description="효과적인 온라인 코딩 교육 전략",
    agents_needed=[
        "research_assistant",
        "pedagogy_advisor",
        "content_writer"
    ]
)
```

### 예제 3: 평가 자료 생성

```python
from agents import AssessmentCreator

creator = AssessmentCreator()

# 퀴즈 생성
quiz = creator.create_quiz(
    topic="데이터 구조",
    num_questions=10,
    difficulty="medium"
)

# 루브릭 생성
rubric = creator.create_rubric(
    assignment_name="최종 프로젝트",
    criteria=["기능성", "코드 품질", "문서화", "창의성"],
    max_score=100
)
```

더 많은 예제는 `examples/` 디렉토리를 참조하세요.

## 📁 프로젝트 구조

```
claude-code/
├── agents/                    # Agent 소스 코드
│   ├── __init__.py
│   ├── base_agent.py         # 기본 Agent 클래스
│   ├── curriculum_designer.py
│   ├── content_writer.py
│   ├── assessment_creator.py
│   ├── pedagogy_advisor.py
│   ├── research_assistant.py
│   └── team_coordinator.py
├── config/                    # 설정 파일
├── examples/                  # 사용 예제
│   ├── basic_usage.py        # 기본 사용법
│   ├── team_collaboration.py # 팀 협업 예제
│   └── custom_course.py      # 커스텀 과정 생성
├── docs/                      # 문서
├── tests/                     # 테스트 코드
├── .env.example              # 환경 변수 템플릿
├── .gitignore
├── requirements.txt          # 의존성
└── README.md                 # 프로젝트 설명
```

## 📖 API 문서

### BaseAgent

모든 Agent의 기본 클래스입니다.

```python
class BaseAgent:
    def __init__(self, name, role, expertise, language="ko", model="gpt-4")
    def process_request(self, request: str, context: Dict) -> str
    def add_to_history(self, role: str, content: str)
    def save_knowledge(self, key: str, value: Any)
    def get_knowledge(self, key: str) -> Any
    def collaborate(self, other_agent: BaseAgent, message: str) -> str
```

### TeamCoordinator

팀을 조율하는 관리자 Agent입니다.

```python
class TeamCoordinator(BaseAgent):
    def create_complete_course(
        self,
        topic: str,
        duration_weeks: int = 4,
        level: str = "intermediate",
        include_assessments: bool = True
    ) -> Dict[str, Any]

    def assign_collaborative_task(
        self,
        task_description: str,
        agents_needed: List[str]
    ) -> Dict[str, str]

    def get_team_status(self) -> Dict[str, Any]
    def generate_course_report(self, topic: str) -> str
```

상세한 API 문서는 `docs/` 디렉토리를 참조하세요.

## 🎯 사용 시나리오

### 시나리오 1: 온라인 강좌 제작자
"새로운 프로그래밍 언어 강좌를 만들고 싶어요."

```python
coordinator = TeamCoordinator()
course = coordinator.create_complete_course(
    topic="Rust 프로그래밍",
    duration_weeks=6,
    level="intermediate"
)
```

### 시나리오 2: 대학 교수
"학기 커리큘럼과 평가 자료가 필요해요."

```python
designer = CurriculumDesigner()
curriculum = designer.design_course_outline("알고리즘", weeks=16)

creator = AssessmentCreator()
midterm = creator.create_quiz("중간고사", num_questions=20)
```

### 시나리오 3: 기업 교육 담당자
"직원 교육 프로그램을 설계해야 해요."

```python
coordinator = TeamCoordinator()
training = coordinator.create_complete_course(
    topic="데이터 분석 실무",
    duration_weeks=2,
    level="beginner"
)
```

## 🔧 고급 사용법

### LLM 모델 변경

```python
from agents import TeamCoordinator

# Claude 사용
coordinator = TeamCoordinator(model="claude-3-opus-20240229")

# GPT-4 사용
coordinator = TeamCoordinator(model="gpt-4")
```

### 커스텀 Agent 생성

```python
from agents import BaseAgent, AgentRole

class CustomAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="나만의 Agent",
            role=AgentRole.CONTENT_WRITER,
            expertise=["특별한 전문분야"]
        )

    def process_request(self, request, context=None):
        # 커스텀 로직 구현
        return "결과"
```

## 🤝 기여 방법

프로젝트에 기여하고 싶으신가요? 환영합니다!

1. 이 저장소를 Fork 하세요
2. 새 브랜치를 생성하세요 (`git checkout -b feature/amazing-feature`)
3. 변경사항을 커밋하세요 (`git commit -m 'Add amazing feature'`)
4. 브랜치에 Push 하세요 (`git push origin feature/amazing-feature`)
5. Pull Request를 생성하세요

### 개발 가이드라인

- Python 3.8 이상 사용
- PEP 8 스타일 가이드 준수
- 모든 새 기능에 대한 테스트 작성
- 문서 업데이트

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 🙏 감사의 말

이 프로젝트는 다음 기술들을 사용합니다:
- OpenAI GPT API
- Anthropic Claude API
- Python 3.8+

## 📞 문의 및 지원

- 이슈: [GitHub Issues](https://github.com/philosophyAIEDU/claude-code/issues)
- 이메일: support@philosophyaiedu.com

## 🗺️ 로드맵

### v1.0 (현재)
- [x] 5개 전문 Agent 구현
- [x] 팀 협업 시스템
- [x] 기본 교육 과정 생성

### v1.1 (계획 중)
- [ ] 실제 LLM API 연동
- [ ] 웹 인터페이스 추가
- [ ] 다국어 지원 (영어, 일본어)
- [ ] 템플릿 시스템

### v2.0 (향후)
- [ ] 학습자 진도 추적
- [ ] 자동 피드백 시스템
- [ ] 협업 기능 강화
- [ ] 클라우드 통합

---

**Made with ❤️ by philosophyAIEDU**

*교육의 미래를 함께 만들어갑니다.*
