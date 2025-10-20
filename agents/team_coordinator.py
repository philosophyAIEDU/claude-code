"""
팀 코디네이터 Agent - 교육 자료팀 전체를 조율하는 관리자
"""

from typing import Dict, Any, Optional, List
from .base_agent import BaseAgent, AgentRole
from .curriculum_designer import CurriculumDesigner
from .content_writer import ContentWriter
from .assessment_creator import AssessmentCreator
from .pedagogy_advisor import PedagogyAdvisor
from .research_assistant import ResearchAssistant


class TeamCoordinator(BaseAgent):
    """
    팀 코디네이터 Agent

    역할:
    - 전체 팀 조율 및 관리
    - 작업 분배 및 조정
    - Agent 간 협업 촉진
    - 통합 프로젝트 관리
    """

    def __init__(self, name: str = "팀 코디네이터", language: str = "ko", model: str = "gpt-4"):
        super().__init__(
            name=name,
            role=AgentRole.TEAM_COORDINATOR,
            expertise=[
                "프로젝트 관리",
                "팀 조율",
                "작업 분배",
                "품질 관리",
                "통합 관리"
            ],
            language=language,
            model=model
        )

        # 팀원 Agent 초기화
        self.team_members = {
            "curriculum_designer": CurriculumDesigner(language=language, model=model),
            "content_writer": ContentWriter(language=language, model=model),
            "assessment_creator": AssessmentCreator(language=language, model=model),
            "pedagogy_advisor": PedagogyAdvisor(language=language, model=model),
            "research_assistant": ResearchAssistant(language=language, model=model)
        }

    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        요청을 분석하고 적절한 Agent에게 할당

        Args:
            request: 작업 요청
            context: 추가 컨텍스트

        Returns:
            처리 결과
        """
        # 요청 분석
        task_type = self._analyze_request(request, context)

        # 적절한 Agent에게 위임
        response = self._delegate_task(task_type, request, context)

        self.add_to_history("user", request)
        self.add_to_history("assistant", response)

        return response

    def _analyze_request(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """요청 유형 분석"""
        request_lower = request.lower()

        if any(keyword in request_lower for keyword in ["커리큘럼", "교육과정", "로드맵", "구조"]):
            return "curriculum"
        elif any(keyword in request_lower for keyword in ["콘텐츠", "자료", "강의", "설명"]):
            return "content"
        elif any(keyword in request_lower for keyword in ["퀴즈", "시험", "평가", "문제"]):
            return "assessment"
        elif any(keyword in request_lower for keyword in ["교수법", "방법", "전략", "효과"]):
            return "pedagogy"
        elif any(keyword in request_lower for keyword in ["조사", "연구", "자료", "트렌드"]):
            return "research"
        else:
            return "general"

    def _delegate_task(self, task_type: str, request: str, context: Optional[Dict[str, Any]]) -> str:
        """작업을 적절한 Agent에게 위임"""
        if task_type == "curriculum":
            return self.team_members["curriculum_designer"].process_request(request, context)
        elif task_type == "content":
            return self.team_members["content_writer"].process_request(request, context)
        elif task_type == "assessment":
            return self.team_members["assessment_creator"].process_request(request, context)
        elif task_type == "pedagogy":
            return self.team_members["pedagogy_advisor"].process_request(request, context)
        elif task_type == "research":
            return self.team_members["research_assistant"].process_request(request, context)
        else:
            return self._handle_general_request(request, context)

    def _handle_general_request(self, request: str, context: Optional[Dict[str, Any]]) -> str:
        """일반적인 요청 처리"""
        return f"""
요청을 분석한 결과, 다음과 같이 처리하겠습니다:

요청: {request}

이 요청은 여러 Agent의 협업이 필요한 복합적인 작업입니다.
create_complete_course() 메서드를 사용하여 전체 과정을 만들어보세요.
"""

    def create_complete_course(
        self,
        topic: str,
        duration_weeks: int = 4,
        level: str = "intermediate",
        include_assessments: bool = True
    ) -> Dict[str, Any]:
        """
        완전한 교육 과정을 팀 협업으로 생성

        Args:
            topic: 주제
            duration_weeks: 기간 (주)
            level: 난이도
            include_assessments: 평가 포함 여부

        Returns:
            완전한 교육 과정 딕셔너리
        """
        print(f"\n{'='*60}")
        print(f"📚 '{topic}' 교육 과정 제작 시작")
        print(f"{'='*60}\n")

        course = {
            "topic": topic,
            "duration_weeks": duration_weeks,
            "level": level,
            "created_by": "Education Agent Team"
        }

        # 1단계: 연구 조사
        print("🔍 1단계: 연구 조사 중...")
        research_context = {
            "depth": "comprehensive",
            "focus_areas": [topic]
        }
        research_result = self.team_members["research_assistant"].process_request(
            f"{topic}에 대한 교육 자료 조사",
            research_context
        )
        course["research"] = research_result
        print("✓ 연구 조사 완료\n")

        # 2단계: 커리큘럼 설계
        print("📋 2단계: 커리큘럼 설계 중...")
        curriculum_context = {
            "duration": f"{duration_weeks}주",
            "level": level
        }
        curriculum = self.team_members["curriculum_designer"].design_course_outline(
            topic, duration_weeks, level
        )
        course["curriculum"] = curriculum
        print("✓ 커리큘럼 설계 완료\n")

        # 3단계: 교수법 자문
        print("💡 3단계: 교수법 자문...")
        pedagogy_advice = self.team_members["pedagogy_advisor"].suggest_teaching_method(
            topic,
            ["주요 개념 이해", "실무 적용 능력"],
            {"duration": duration_weeks * 5}  # 주당 5시간 가정
        )
        course["pedagogy"] = pedagogy_advice
        print("✓ 교수법 자문 완료\n")

        # 4단계: 콘텐츠 작성
        print("✍️  4단계: 콘텐츠 작성 중...")
        content = {}
        for week in range(1, duration_weeks + 1):
            week_topic = f"{topic} - {week}주차"
            week_content = self.team_members["content_writer"].write_lecture_notes(
                week_topic, "medium"
            )
            content[f"week_{week}"] = week_content
        course["content"] = content
        print("✓ 콘텐츠 작성 완료\n")

        # 5단계: 평가 자료 제작
        if include_assessments:
            print("📝 5단계: 평가 자료 제작 중...")
            assessments = {}

            # 주차별 퀴즈
            for week in range(1, duration_weeks + 1):
                quiz = self.team_members["assessment_creator"].create_quiz(
                    f"{topic} {week}주차",
                    num_questions=5,
                    difficulty=level
                )
                assessments[f"week_{week}_quiz"] = quiz

            # 최종 프로젝트
            final_project = self.team_members["assessment_creator"].create_project_assignment(
                topic,
                "2주",
                [
                    "핵심 개념 적용",
                    "창의적 문제 해결",
                    "체계적 문서화"
                ]
            )
            assessments["final_project"] = final_project

            course["assessments"] = assessments
            print("✓ 평가 자료 제작 완료\n")

        print(f"{'='*60}")
        print(f"🎉 '{topic}' 교육 과정 제작 완료!")
        print(f"{'='*60}\n")

        # 과정 저장
        self.save_knowledge(f"complete_course_{topic}", course)

        return course

    def get_team_status(self) -> Dict[str, Any]:
        """팀 전체 상태 조회"""
        status = {
            "coordinator": self.get_status(),
            "team_members": {}
        }

        for role, agent in self.team_members.items():
            status["team_members"][role] = agent.get_status()

        return status

    def assign_collaborative_task(
        self,
        task_description: str,
        agents_needed: List[str]
    ) -> Dict[str, str]:
        """
        협업 작업 할당

        Args:
            task_description: 작업 설명
            agents_needed: 필요한 Agent 역할 리스트

        Returns:
            각 Agent의 결과 딕셔너리
        """
        results = {}

        for agent_role in agents_needed:
            if agent_role in self.team_members:
                agent = self.team_members[agent_role]
                result = agent.process_request(task_description)
                results[agent_role] = result

        return results

    def generate_course_report(self, topic: str) -> str:
        """
        과정 보고서 생성

        Args:
            topic: 주제

        Returns:
            보고서 내용
        """
        course = self.get_knowledge(f"complete_course_{topic}")

        if not course:
            return f"'{topic}'에 대한 과정 정보를 찾을 수 없습니다."

        report = f"""
# 교육 과정 보고서: {topic}

## 과정 개요
- **주제**: {course.get('topic')}
- **기간**: {course.get('duration_weeks')}주
- **수준**: {course.get('level')}
- **제작팀**: {course.get('created_by')}

## 커리큘럼 구조
{course.get('curriculum', '정보 없음')}

## 교수법 전략
{course.get('pedagogy', '정보 없음')}

## 콘텐츠 개요
- 총 {len(course.get('content', {}))}개의 주차별 콘텐츠
- 각 주차별 상세 학습 자료 포함

## 평가 체계
{len(course.get('assessments', {}))}개의 평가 도구 포함

---
*보고서 생성일: {self.name}*
"""
        return report
